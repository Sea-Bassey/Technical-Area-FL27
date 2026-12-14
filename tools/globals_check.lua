-- lists every global read (GGET) in a Lua file's bytecode, with line numbers (LuaJIT 2.1)
local jutil = require("jit.util")
local bit = require("bit")
local GGET, GSET = 54, 55
local out = {}
local function walk(fn)
    local info = jutil.funcinfo(fn)
    local pc = 1
    while true do
        local ins = jutil.funcbc(fn, pc)
        if not ins then break end
        local op = bit.band(ins, 0xff)
        if op == GGET or op == GSET then
            local d = bit.rshift(ins, 16)
            local name = jutil.funck(fn, -d - 1)
            out[#out + 1] = { op == GGET and "get" or "set", tostring(name), jutil.funcinfo(fn, pc).currentline or 0 }
        end
        pc = pc + 1
    end
    for i = -1, -(info.gcconsts or 0), -1 do
        local k = jutil.funck(fn, i)
        if type(k) == "proto" or (type(k) == "function") then walk(k) end
    end
end
return function(src, chunk)
    local f = assert(loadstring(src, chunk))
    walk(f)
    return out
end
