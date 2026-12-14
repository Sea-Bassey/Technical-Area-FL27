#!/usr/bin/env python3
"""The whole loop without the game: the Lua module installs into a fake process memory, the patched routine is
entered in the emulator the way the game enters it, and the module's log must show what was "pressed".
    pip install lupa keystone-engine unicorn
"""
import struct, tempfile, pathlib, os, time
from lupa import luajit21 as lj
from unicorn import Uc, UC_ARCH_X86, UC_MODE_64
from unicorn.x86_const import *

HERE = pathlib.Path(__file__).parent
BASE, SITE_RVA, ANCHOR_RVA, CAVE = 0x140000000, 0xE42E60, 0x14B6A60, 0x7FF000000000
SITE = bytes.fromhex("40574883EC6048C7442428FEFFFFFF")
ANCHOR = bytes.fromhex("488B05A9F32402C3")

def run(site_bytes=SITE):
    mem = {}
    def poke(a, b):
        for i, c in enumerate(b): mem[a + i] = c
    poke(BASE + SITE_RVA, site_bytes); poke(BASE + ANCHOR_RVA, ANCHOR)
    out = tempfile.mkdtemp(); os.makedirs(os.path.join(out, "modules"))
    L = lj.LuaRuntime(unpack_returned_tuples=True, encoding=None)
    g = L.globals()
    logs = []
    g[b"log"] = lambda s: logs.append(s)
    L.execute(b"""
        local M = {}
        memory = {
          read = function(a, n) return PY_read(a, n) end, write = function(a, s) PY_write(a, s) end,
          pack = function(f, v) local n, t = (f == "u64") and 8 or 4, {}; for i = 1, n do t[i] = string.char(v % 256); v = math.floor(v / 256) end; return table.concat(t) end,
          unpack = function(f, s) local v = 0; for i = #s, 1, -1 do v = v * 256 + s:byte(i) end; return v end,
          hex = function(a) return string.format("0x%x", a) end,
          search_process = function(pat) return PY_find(pat) end,
          allocate_codecave = function() return 0x7FF000000000 end }
    """)
    g[b"PY_read"] = lambda a, n: bytes(mem.get(int(a) + i, 0) for i in range(int(n)))
    g[b"PY_write"] = lambda a, s: poke(int(a), s)
    def find(pat):          # as the game would: only where those bytes really are
        a = BASE + ANCHOR_RVA
        return a if bytes(mem.get(a + i, 0) for i in range(len(pat))) == pat else None
    g[b"PY_find"] = find
    mod = L.execute((HERE / "ml_event_recorder.lua").read_bytes())
    handlers = {}
    ctx = L.table_from({b"sider_dir": (out + os.sep).encode(), b"register": lambda name, fn: handlers.__setitem__(name, fn)})
    L.execute(b"io_open = io.open; io.open = function(p, mode) return io_open((p:gsub('\\\\', '/')), mode) end")
    mod[b"init"](ctx)
    return mem, handlers, out, logs, ctx

def press(mem, name, dl=0):
    """enter the routine at its patched first byte with rcx = a screen, r8 = the name"""
    mu = Uc(UC_ARCH_X86, UC_MODE_64)
    for base in (BASE + (SITE_RVA & ~0xFFF), CAVE, 0x200000, 0x300000, 0x400000): mu.mem_map(base, 0x10000 if base == 0x200000 else 0x2000 if base == CAVE else 0x1000)
    mu.mem_write(BASE + (SITE_RVA & ~0xFFF), bytes(mem.get(BASE + (SITE_RVA & ~0xFFF) + i, 0x90) for i in range(0x1000)))
    mu.mem_write(CAVE, bytes(mem.get(CAVE + i, 0) for i in range(0x1400)))
    mu.mem_write(0x300000, struct.pack("<Q", BASE + 0x26AE818)); mu.mem_write(0x400000, name + b"\0")
    mu.reg_write(UC_X86_REG_RCX, 0x300000); mu.reg_write(UC_X86_REG_RDX, dl); mu.reg_write(UC_X86_REG_R8, 0x400000); mu.reg_write(UC_X86_REG_RSP, 0x208000)
    mu.emu_start(BASE + SITE_RVA, BASE + SITE_RVA + 15, count=2000)
    assert mu.reg_read(UC_X86_REG_RSP) == 0x208000 - 8 - 0x60
    assert mu.reg_read(UC_X86_REG_RIP) == BASE + SITE_RVA + 15
    for i, c in enumerate(bytes(mu.mem_read(CAVE, 0x1400))): mem[CAVE + i] = c       # what the recorder wrote

if __name__ == "__main__":
    mem, h, out, logs, ctx = run()
    site = bytes(mem[BASE + SITE_RVA + i] for i in range(15))
    assert site[:6] == b"\xff\x25\0\0\0\0" and struct.unpack("<Q", site[6:14])[0] == CAVE + 0x100 and site[14] == 0x90, site.hex()
    for name, dl in ((b"match", 0), (b"skipmatch", 0), (b"match", 1)): press(mem, name, dl)
    time.sleep(1.1); h[b"display_frame"](ctx)
    log = open(os.path.join(out, "modules", "ml_events.log")).read().splitlines()
    assert [l.split(" | ")[2] for l in log] == ["match", "skipmatch", "match"] and log[2].split(" | ")[3] == "1" and log[0].split(" | ")[4] == "0x26AE818" and log[0].split(" | ")[5] == "0x000300000", log
    summ = open(os.path.join(out, "modules", "ml_events_summary.txt")).read().splitlines()
    assert summ[1].startswith("match | 2 | 0,1 | 0x26AE818") and summ[2].startswith("skipmatch | 1 |"), summ
    text = h[b"overlay_on"](ctx); assert b"3 exits seen, 2 different names" in text, text
    # a routine somebody else has hooked is left alone
    mem2, h2, out2, logs2, _ = run(site_bytes=b"\xff\x25\0\0\0\0" + struct.pack("<Q", 0x7FE000000000) + b"\x90")
    assert bytes(mem2[BASE + SITE_RVA + i] for i in range(6)) == b"\xff\x25\0\0\0\0" and struct.unpack("<Q", bytes(mem2[BASE + SITE_RVA + 6 + i] for i in range(8)))[0] == 0x7FE000000000
    assert any(b"already hooked" in l for l in logs2), logs2
    print("module test passed: install, three presses recorded and logged, foreign hook left alone")
