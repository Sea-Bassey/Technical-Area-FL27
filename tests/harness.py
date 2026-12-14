"""Runs technical_area.lua under LuaJIT 2.1 (the game's Lua) with a mocked sider ctx, transfer module and ta.dll.
   pip install lupa ;  python3 tests/harness.py            (from the repository folder)
   Each test_* function below gets a fresh game; add tests there."""
import os, sys, shutil, tempfile, traceback
from lupa import luajit21 as lj

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "src", "technical_area.lua")

class Game:
    def __init__(self, date="2026-11-18", window=None, dir=None, before=None):
        # dir: the folder of an earlier Game, for a second session on the same files; before(MOCK): set up the mock before the module starts
        self.dir = dir or tempfile.mkdtemp(prefix="ta_")
        if not dir:
            os.makedirs(os.path.join(self.dir, "modules", "technical_area"))
            open(os.path.join(self.dir, "modules", "technical_area", "ta.dll"), "wb").close()
            open(os.path.join(self.dir, "sider.log"), "w").write("hr=0x0, IDXGISwapChain: 00000000D04B1FB0\n")
        self.L = lj.LuaRuntime(unpack_returned_tuples=True)
        g = self.L.globals()
        self.logs = []
        g.log = lambda s: self.logs.append(str(s))
        self.L.execute(open(os.path.join(HERE, "mock.lua"), encoding="utf-8").read())
        self.L.execute("pcall, xpcall, require = nil, nil, nil")      # as in Sider: a module that calls one of them fails here too
        g.MOCK.date = date
        g.MOCK.window = window
        if before: before(g.MOCK)
        src = open(SRC, encoding="utf-8", errors="replace").read()
        load = self.L.eval('function(s) local f, e = loadstring(s, "@technical_area.lua"); if not f then error(e) end; return f() end')
        self.m = load(src)
        self.ctx = g.MOCK.ctx(self.dir + "\\")
        self.g = g
        self.m.init(self.ctx)
        assert g.MOCK.frame is not None, "module did not register display_frame: " + "\n".join(self.logs[-5:])
    def frames(self, n=1):
        for _ in range(n): self.g.MOCK.frame(self.ctx)
    def open(self, on=True):
        self.g.MOCK.open = 1 if on else 0
        self.frames(130)            # the swap chain is looked up after 120 frames
    def cmd(self, s):
        self.g.MOCK.scout = s; self.frames(2)
    def act(self, k, pid=0):
        self.g.MOCK.action = k; self.g.MOCK.action_pid = pid; self.frames(2)
    def day(self, date, window="keep"):
        self.g.MOCK.date = date
        if window != "keep": self.g.MOCK.window = window
        self.frames(700)            # the inbox check runs every 600 frames
    def state(self):
        d = {}
        for line in str(self.g.MOCK.state or "").split("\n"):
            k, _, v = line.partition("\t")
            if k: d[k] = v
        return d
    def rows(self, prefix):
        s = self.state(); n = int(s.get(prefix + ".n", "0") or 0)
        return [s.get("%s.%d" % (prefix, i), "").split("|") for i in range(1, n + 1)]
    def inbox(self):
        return self.rows("in")
    def close(self):
        shutil.rmtree(self.dir, ignore_errors=True)

def run(tests):
    bad = 0
    for t in tests:
        gm = None
        try:
            gm = t()
            print("ok   ", t.__name__)
        except Exception:
            bad += 1
            print("FAIL ", t.__name__); traceback.print_exc()
        finally:
            if gm: gm.close()
    print("%d tests, %d failed, %s" % (len(tests), bad, "LuaJIT"))
    return bad

if __name__ == "__main__":
    import tests_ta
    sys.exit(1 if run([getattr(tests_ta, n) for n in sorted(dir(tests_ta)) if n.startswith("test_")]) else 0)
