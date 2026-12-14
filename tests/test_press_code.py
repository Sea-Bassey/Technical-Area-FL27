# The code Technical Area puts in its cave for the home screen's buttons: checked against an assembler, then run.
import sys, os, struct
sys.path.insert(0, os.path.dirname(__file__))
from harness import Game
from keystone import Ks, KS_ARCH_X86, KS_MODE_64
from unicorn import Uc, UC_ARCH_X86, UC_MODE_64, UC_HOOK_CODE
from unicorn.x86_const import *

C = 0x7FD000000000
THIS, LEAVE_AT, ORDER, FLAG, SLOT, DONE, NAME, CNT, TID, ORIG, ROUT, STUBS, STUB = 0x8, 0x10, 0x18, 0x1C, 0x20, 0x24, 0x40, 0x100, 0x300, 0x500, 0x900, 0xA00, 56

def lua_blob():
    g = Game(date="2026-11-01")
    h = g.L.eval('(function() local r, s = TA_PRESS.blob(); return ((r .. "|SPLIT|" .. s):gsub(".", function(c) return string.format("%02x", c:byte()) end)) end)()')
    r, s = bytes.fromhex(h).split(b"|SPLIT|")
    return r, s

def dis(code, at):
    from capstone import Cs, CS_ARCH_X86, CS_MODE_64
    return [(i.address, i.mnemonic, i.op_str) for i in Cs(CS_ARCH_X86, CS_MODE_64).disasm(code, at)]

def test_reads_back_as_meant():
    r, s = lua_blob()
    assert len(s) == STUB * 96 and len(r) <= 0x100
    A = lambda o: "0x%x" % (C + o)
    R = dis(r, C + ROUT)
    got = [m for _, m, _ in R]
    assert got == ["cmp", "jne", "ret", "push", "push", "push", "push", "sub", "movdqu", "movdqu", "movdqu", "movdqu", "mov", "inc", "mov", "lea", "call",
                   "movdqu", "movdqu", "movdqu", "movdqu", "add", "pop", "pop", "pop", "pop", "ret"], got
    rip = lambda a, o, nxt: "rip + 0x%x" % (C + o - nxt) if C + o >= nxt else "rip - 0x%x" % (nxt - C - o)
    nxt = lambda k: R[k + 1][0]
    assert rip(0, ORDER, nxt(0)) in R[0][2] and rip(0, ORDER, nxt(12)) in R[12][2] and rip(0, DONE, nxt(13)) in R[13][2]
    assert R[14][2].startswith("edx") and rip(0, FLAG, nxt(14)) in R[14][2] and R[15][2].startswith("r8") and rip(0, NAME, nxt(15)) in R[15][2] and rip(0, LEAVE_AT, nxt(16)) in R[16][2]
    for n in (0, 9, 90, 95):
        S = dis(s[STUB * n:STUB * n + 50], C + STUBS + STUB * n)
        assert [m for _, m, _ in S] == ["mov", "inc", "mov", "mov", "cmp", "jne", "call", "jmp"], S
        e = lambda k: S[k + 1][0] if k + 1 < len(S) else S[k][0] + 6
        assert rip(0, THIS, e(0)) in S[0][2] and "rcx" in S[0][2] and rip(0, CNT + 4 * n, e(1)) in S[1][2] and "gs:[0x48]" in S[2][2]
        assert rip(0, TID + 4 * n, e(3)) in S[3][2] and rip(0, SLOT, e(4)) in S[4][2] and S[4][2].endswith(", %s" % (hex(n) if n > 9 else str(n)))
        assert S[5][2] == "0x%x" % S[7][0] and S[6][2] == A(ROUT) and rip(0, ORIG + 8 * n, e(7)) in S[7][2]

def run(order, slot, call_slot):
    r, s = lua_blob()
    mu = Uc(UC_ARCH_X86, UC_MODE_64)
    mu.mem_map(C, 0x2000); mu.mem_map(0x10000, 0x10000); mu.mem_map(0x140000000, 0x10000); mu.mem_map(0x20000000, 0x1000)
    mu.mem_write(C + ROUT, r); mu.mem_write(C + STUBS, s)
    LEAVE, ORIGF, END = 0x140001000, 0x140002000, 0x140003000
    mu.mem_write(LEAVE, b"\x48\x31\xc9\x48\x31\xd2\x4d\x31\xc0\x4d\x31\xc9\x66\x0f\xef\xc0\xc3")   # wipes what it was given, as a real routine may
    mu.mem_write(ORIGF, b"\xc3")
    mu.mem_write(C + LEAVE_AT, struct.pack("<Q", LEAVE))
    for i in range(91): mu.mem_write(C + ORIG + 8 * i, struct.pack("<Q", ORIGF))
    mu.mem_write(C + SLOT, struct.pack("<I", slot)); mu.mem_write(C + ORDER, struct.pack("<I", order))
    mu.mem_write(C + NAME, b"skipmatch\0"); mu.mem_write(C + FLAG, struct.pack("<I", 0))
    mu.reg_write(UC_X86_REG_GS_BASE, 0x20000000); mu.mem_write(0x20000048, struct.pack("<I", 4242))
    sp = 0x18000 - 8                      # as at the start of any routine: the return address is on top, the stack 8 off 16
    mu.mem_write(sp, struct.pack("<Q", END)); mu.reg_write(UC_X86_REG_RSP, sp)
    mu.reg_write(UC_X86_REG_RCX, 0x1111); mu.reg_write(UC_X86_REG_RDX, 0x2222); mu.reg_write(UC_X86_REG_R8, 0x3333); mu.reg_write(UC_X86_REG_R9, 0x4444)
    seen = {}
    def hook(u, addr, size, _):
        if addr == LEAVE:
            seen["leave"] = (u.reg_read(UC_X86_REG_RCX), u.reg_read(UC_X86_REG_RDX) & 0xFF, bytes(u.mem_read(u.reg_read(UC_X86_REG_R8), 10)), u.reg_read(UC_X86_REG_RSP) % 16)
        if addr == ORIGF:
            seen["orig"] = (u.reg_read(UC_X86_REG_RCX), u.reg_read(UC_X86_REG_RDX), u.reg_read(UC_X86_REG_R8), u.reg_read(UC_X86_REG_R9), u.reg_read(UC_X86_REG_RSP))
    mu.hook_add(UC_HOOK_CODE, hook)
    mu.emu_start(C + STUBS + STUB * call_slot, END, count=500)
    rd = lambda o: struct.unpack("<I", mu.mem_read(C + o, 4))[0]
    return seen, rd, struct.unpack("<Q", mu.mem_read(C + THIS, 8))[0], sp

def test_an_order_is_carried_out_once_by_the_chosen_routine():
    seen, rd, this, sp = run(1, 9, 9)
    assert seen["leave"] == (0x1111, 0, b"skipmatch\0", 8), seen       # called as the game calls it: stack 8 off 16 inside
    assert seen["orig"] == (0x1111, 0x2222, 0x3333, 0x4444, sp), seen  # the game's routine gets everything back untouched
    assert rd(ORDER) == 0 and rd(DONE) == 1 and rd(CNT + 36) == 1 and rd(TID + 36) == 4242 and this == 0x1111

def test_other_routines_and_no_order_only_count():
    seen, rd, this, sp = run(1, 9, 34)
    assert "leave" not in seen and seen["orig"][4] == sp and rd(ORDER) == 1 and rd(CNT + 4 * 34) == 1
    seen, rd, this, sp = run(0, 9, 9)
    assert "leave" not in seen and seen["orig"] == (0x1111, 0x2222, 0x3333, 0x4444, sp) and rd(DONE) == 0

if __name__ == "__main__":
    for k, v in list(globals().items()):
        if k.startswith("test_"): v(); print("ok", k)
