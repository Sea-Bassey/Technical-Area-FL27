"""Every global the module reads must be set somewhere in it, or come from LuaJIT or Sider.
   A local used outside its block compiles to a global read of nil: 0.86.1 froze the whole app that way (u21_save)."""
import os
from lupa import luajit21 as lj

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
PROVIDED = set("""assert error ipairs pairs tostring tonumber type unpack string table math os io bit ffi jit log memory
getmetatable rawget rawset rawequal loadstring load collectgarbage _G _VERSION coroutine debug package gcinfo newproxy
match""".split())     # match: Sider's match library

def test_no_unknown_globals():
    L = lj.LuaRuntime(encoding=None)
    walk = L.eval(b"function(s) return loadstring(s)() end")(open(os.path.join(ROOT, "tools", "globals_check.lua"), "rb").read())
    rows = [(r[1].decode(), r[2].decode(), int(r[3])) for r in walk(open(os.path.join(ROOT, "src", "technical_area.lua"), "rb").read(), b"@technical_area.lua").values()]
    sets = {n for k, n, _ in rows if k == "set"}
    bad = sorted({(n, l) for k, n, l in rows if k == "get" and n not in sets and n not in PROVIDED})
    assert not bad, "globals read but never set (a local out of scope?): %s" % bad
