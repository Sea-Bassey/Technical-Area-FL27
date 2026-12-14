#!/usr/bin/env python3
"""Assembles hook.asm (keystone) and runs it in an emulator (unicorn) before anyone runs it in the game.
Prints the code as hex for ml_event_recorder.lua and fails loudly if any check does not hold.
    pip install keystone-engine unicorn
"""
import re, struct, sys, pathlib
from keystone import Ks, KS_ARCH_X86, KS_MODE_64
from unicorn import Uc, UC_ARCH_X86, UC_MODE_64, UcError
from unicorn.x86_const import *

HERE = pathlib.Path(__file__).parent
RESUME, MAGIC, ENABLED, COUNT, NEXT, TAILF, CODE, RING, REC, NREC, SIZE, TAIL_LEN = 0x000, 0x008, 0x00C, 0x010, 0x018, 0x020, 0x100, 0x400, 64, 64, 0x1400, 20

def assemble():
    """hook.asm is written for nasm; keystone wants "ptr" and gas directives, and the data laid out in front of the code"""
    src = []
    for line in (HERE / "hook.asm").read_text().splitlines():
        line = line.split(";")[0].rstrip()
        if not line.strip() or line.strip().startswith(("bits", "default", "org")): continue
        line = re.sub(r"\[rel (\w+)\]", lambda m: "[rip + %s]" % m.group(1), line)
        line = re.sub(r"\b(byte|dword|qword) \[", lambda m: m.group(1) + " ptr [", line)
        src.append(line)
    text = ("resume: .quad 0\nmagic: .long 0\nenabled: .long 0\ncount: .long 0\n.long 0\nnext: .quad 0\ntailf: .quad 0\n.org 0x%x\n" % CODE) + "\n".join(src) + ("\ncode_end:\n.org 0x%x\nring: .byte 0\n" % RING)
    ks = Ks(KS_ARCH_X86, KS_MODE_64)
    out, _ = ks.asm(text, 0)
    out = bytes(out)
    assert len(out) == RING + 1, len(out)
    end = len(out[CODE:RING].rstrip(b"\0"))        # the stub ends in a jump through memory (FF 25 + 4 bytes of distance): keep all of it
    code = out[CODE:CODE + end]
    while not (len(code) >= 6 and code[-6:-4] == b"\xff\x25"): end += 1; code = out[CODE:CODE + end]
    return code

CAVE, STACK, OBJ, STR, FUNC = 0x7FF000000000, 0x200000, 0x300000, 0x400000, 0x140E42E60
REGS = [UC_X86_REG_RAX, UC_X86_REG_RBX, UC_X86_REG_RCX, UC_X86_REG_RDX, UC_X86_REG_RSI, UC_X86_REG_RDI, UC_X86_REG_R8, UC_X86_REG_R9,
        UC_X86_REG_R10, UC_X86_REG_R11, UC_X86_REG_R12, UC_X86_REG_R13, UC_X86_REG_R14, UC_X86_REG_R15, UC_X86_REG_RBP]

def machine(code, enabled=1, count=0):
    mu = Uc(UC_ARCH_X86, UC_MODE_64)
    mu.mem_map(CAVE, 0x2000); mu.mem_map(STACK, 0x10000); mu.mem_map(OBJ, 0x1000); mu.mem_map(STR, 0x1000); mu.mem_map(FUNC & ~0xFFF, 0x1000)
    mu.mem_write(CAVE + RESUME, struct.pack("<Q", FUNC + 15)); mu.mem_write(CAVE + MAGIC, b"MLER")
    mu.mem_write(CAVE + ENABLED, struct.pack("<I", enabled)); mu.mem_write(CAVE + COUNT, struct.pack("<I", count))
    mu.mem_write(CAVE + CODE, code)
    tail = CAVE + CODE + len(code) - TAIL_LEN
    mu.mem_write(CAVE + NEXT, struct.pack("<Q", tail)); mu.mem_write(CAVE + TAILF, struct.pack("<Q", tail))
    mu.mem_write(OBJ, struct.pack("<Q", 0x1426AE818))
    return mu

def call(mu, name, rcx=OBJ, dl=0, r8=None):
    """runs the stub once as the game would enter it; returns the registers after, checks what must not change"""
    if name is not None: mu.mem_write(STR, name + b"\0"); r8 = STR if r8 is None else r8
    before = {}
    for i, r in enumerate(REGS): mu.reg_write(r, 0x1111111100000000 + i * 0x101)
    mu.reg_write(UC_X86_REG_RCX, rcx); mu.reg_write(UC_X86_REG_RDX, 0xAABBCC00 | dl); mu.reg_write(UC_X86_REG_R8, r8 or 0)
    sp = STACK + 0x8000; mu.reg_write(UC_X86_REG_RSP, sp)
    for r in REGS: before[r] = mu.reg_read(r)
    mu.emu_start(CAVE + CODE, FUNC + 15, count=2000)
    assert mu.reg_read(UC_X86_REG_RIP) == FUNC + 15, "did not come back to the routine"
    for r in REGS: assert mu.reg_read(r) == before[r], "a register changed"
    assert mu.reg_read(UC_X86_REG_RSP) == sp - 8 - 0x60, "the stack is not where the replaced bytes leave it"
    assert struct.unpack("<Q", mu.mem_read(sp - 8, 8))[0] == before[UC_X86_REG_RDI], "rdi was not pushed"
    assert struct.unpack("<q", mu.mem_read(sp - 8 - 0x60 + 0x28, 8))[0] == -2, "the -2 marker was not written"

def rec(mu, i):
    b = bytes(mu.mem_read(CAVE + RING + (i % NREC) * REC, REC))
    assert struct.unpack("<Q", b[8:16])[0] in (OBJ, 0), "the screen object is stored beside its class"
    return struct.unpack("<Q", b[:8])[0], b[16], struct.unpack("<I", b[20:24])[0], b[24:].split(b"\0")[0]

def count(mu): return struct.unpack("<I", mu.mem_read(CAVE + COUNT, 4))[0]

def tests(code):
    mu = machine(code)
    call(mu, b"match", dl=0); call(mu, b"skipmatch", dl=1)
    assert count(mu) == 2 and rec(mu, 0) == (0x1426AE818, 0, 0, b"match") and rec(mu, 1) == (0x1426AE818, 1, 1, b"skipmatch"), (rec(mu, 0), rec(mu, 1))
    call(mu, b"x" * 80); assert rec(mu, 2)[3] == b"x" * 39, "a long name is cut at 39"
    call(mu, b"ab\x01cd"); assert rec(mu, 3)[3] == b"ab", "stops at the first byte that is not text"
    call(mu, b""); assert rec(mu, 4)[3] == b"" and count(mu) == 5
    call(mu, None, r8=0); call(mu, b"z", rcx=0); assert count(mu) == 5, "a null name or a null screen is not recorded"
    # the name ends right at the end of mapped memory: the copy must not read past its NUL
    mu.mem_write(STR + 0xFFA, b"tail!\0"); call(mu, None, r8=STR + 0xFFA); assert rec(mu, 5)[3] == b"tail!"
    # off: nothing is written
    off = machine(code, enabled=0); call(off, b"match"); assert count(off) == 0 and rec(off, 0)[3] == b""
    # the ring wraps and never writes outside itself
    w = machine(code, count=62)
    for k in range(5): call(w, b"n%d" % k)
    assert [rec(w, i)[3] for i in (62, 63, 0, 1, 2)] == [b"n0", b"n1", b"n2", b"n3", b"n4"] and count(w) == 67
    assert bytes(w.mem_read(CAVE + 0x28, CODE - 0x28)) == b"\0" * (CODE - 0x28), "wrote below the code"
    assert code[-TAIL_LEN:-6] == bytes.fromhex("574883EC6048C7442428FEFFFFFF"), "the tail is the replaced instructions (push rdi without its spare prefix) and a jump"
    assert bytes(w.mem_read(CAVE + CODE, len(code))) == code, "the code changed itself"
    assert CODE + len(code) <= RING and RING + NREC * REC <= SIZE
    assert bytes(w.mem_read(CAVE + SIZE, 0x100)) == b"\0" * 0x100, "wrote past the ring"
    chain(code)
    return 12

def chain(code):
    """Technical Area's dismissal hook (Touchline's cave) asked to come next: the press is recorded, then its route stub
    runs as if it sat on the routine itself. Armed, "match" must come out as the game's own "skipmatch" pointer."""
    ta = (HERE.parent.parent / "src" / "technical_area.lua").read_text()
    hexs = "".join(re.findall(r'"([0-9A-F]{20,})"', ta[ta.index("local HEX ="):ta.index("local JUMP")]))
    tacode = bytes.fromhex(hexs)
    TA, SKIP = 0x7FE000000000, 0x1426ADCF0
    for armed in (0, 1):
        mu = machine(code)
        mu.mem_map(TA, 0x1000)
        mu.mem_write(TA + 0x100, tacode)
        mu.mem_write(TA + 0x28, struct.pack("<Q", 0x1426AE818)); mu.mem_write(TA + 0x38, struct.pack("<Q", SKIP)); mu.mem_write(TA + 0x40, struct.pack("<Q", FUNC + 15))
        mu.mem_write(TA + 0x54, struct.pack("<I", armed))
        mu.mem_write(CAVE + NEXT, struct.pack("<Q", TA + 0x100))
        mu.mem_write(STR, b"match\0")
        for i, r in enumerate(REGS): mu.reg_write(r, 0x2222222200000000 + i)
        mu.reg_write(UC_X86_REG_RCX, OBJ); mu.reg_write(UC_X86_REG_RDX, 0); mu.reg_write(UC_X86_REG_R8, STR)
        sp = STACK + 0x8000; mu.reg_write(UC_X86_REG_RSP, sp)
        mu.emu_start(CAVE + CODE, FUNC + 15, count=4000)
        assert mu.reg_read(UC_X86_REG_RIP) == FUNC + 15 and mu.reg_read(UC_X86_REG_RSP) == sp - 8 - 0x60
        assert rec(mu, 0)[3] == b"match", "the press was not recorded before the hand-over"
        assert mu.reg_read(UC_X86_REG_R8) == (SKIP if armed else STR), "armed: skipmatch; not armed: untouched"
        assert struct.unpack("<I", mu.mem_read(TA + 0x58, 4))[0] == armed, "the dismissal hook's own 'routed' flag"

if __name__ == "__main__":
    code = assemble()
    n = tests(code)
    print("%d checks passed, %d bytes" % (n, len(code)))
    print(code.hex().upper())
    lua = HERE / "ml_event_recorder.lua"
    if lua.exists():
        m = re.search(r'local HOOK_HEX = "([0-9A-F]*)"', lua.read_text())
        if not m or m.group(1) != code.hex().upper(): sys.exit("ml_event_recorder.lua does not carry this code: paste the hex above into HOOK_HEX")
        print("ml_event_recorder.lua carries the same code")
