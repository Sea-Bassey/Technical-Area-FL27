-- ml_event_recorder.lua 1.3: writes down the name of every screen exit the game makes, for research.
--
-- Football Life's menus are screens joined by flow scripts. When you press a button, the screen you are on
-- leaves with a named result ("match", "skipmatch", ...) through one routine, and the flow script decides
-- where that name leads. This module puts a small recorder in front of that routine (FL_2027.exe RVA
-- 0xE42E60) and logs each name, the screen's class and a flag, so a button can be tied to its name.
-- It only reads. It changes nothing the game does, writes no save, and calls no game code.
--
-- Use: add  lua.module = "ml_event_recorder.lua"  to sider.ini, start the game, open the Sider overlay on
-- this module's page, then press the buttons you want to know about. Keys while this page is shown:
--   R  recording on / off (on at start)        M  write a marker line (do this before each button)
--   C  clear the summary
-- Output, in SiderAddons\modules:
--   ml_events.log           every exit as it happened: time | number | name | flag | screen class | screen object | marker
--   ml_events_summary.txt   each different name once, with how often and from which screen classes
-- Remove the module line again when you are done: the recorder is for research, not for play.
--
-- Safety: the routine's first 15 bytes are compared before anything is written; if they differ (another game
-- build, or another mod is hooked there) it does nothing. Technical Area 0.53 and later knows the recorder:
-- when it arms a dismissal it asks to come next (the "next" field) instead of patching the routine, so both work.
-- The recorder's machine code is hook.asm, assembled and run in an emulator by build_hook.py.

local m = { version = "1.3" }

-- Where the game sits in memory: found by a short routine that no mod rewrites (the same one ML_FastForward uses).
-- 1.1 looked for a piece of code that Mod Studio's caps rewrite at load, so it never found it in a GigaPack game.
local BASE, ANCHOR_RVA = 0x140000000, 0x14B6A60
local ANCHOR = "\x48\x8B\x05\xA9\xF3\x24\x02\xC3"        -- mov rax, [rip + 0x224F3A9]; ret
local SITE_RVA = 0xE42E60
local SITE = "\x40\x57\x48\x83\xEC\x60\x48\xC7\x44\x24\x28\xFE\xFF\xFF\xFF"       -- push rdi; sub rsp,60h; mov qword [rsp+28h],-2
local RESUME, MAGIC_AT, MAGIC, ENABLED, COUNT, NEXT, TAILF, CODE, RING, REC, NREC, SIZE, TAIL_LEN = 0x000, 0x008, "MLER", 0x00C, 0x010, 0x018, 0x020, 0x100, 0x400, 64, 64, 0x1400, 20
local HOOK_HEX = "833D05FFFFFF01755F4D85C0745A4885C9745550535657B801000000F00FC105ECFEFFFF89C383E33FC1E306488D3DCD0200004801DF488B3148893748894F0888571089471431DB418A04183C20720F3C7E770B88441F18FFC383FB2772E9C6441F18005F5E5B58FF25AAFEFFFF574883EC6048C7442428FEFFFFFFFF257EFEFFFF"
local JUMP = "\xFF\x25\x00\x00\x00\x00"

local cave, status, seen, last_poll, marker, mark_n = nil, "not started", 0, 0, "", 0
local summary, order = {}, {}
local dir = ""

-- never tonumber(s, 16) on a pointer: Sider's LuaJIT stops at 0xFFFFFFFF
local function num(addr)
    if not addr then return nil end
    local s = tostring(memory.hex(addr) or ""):gsub("%s", ""):gsub("^0[xX]", "")
    if s == "" or s:find("[^%x]") then return nil end
    local n = 0
    for i = 1, #s do n = n * 16 + tonumber(s:sub(i, i), 16) end
    return n
end
local function rd(addr, len) local d = memory.read(addr, len); if d and #d == len then return d end end
local function u32(addr) local d = rd(addr, 4); return d and tonumber(memory.unpack("u32", d)) or 0 end
local function w32(addr, v) memory.write(addr, memory.pack("u32", v)) end
local function code() return (HOOK_HEX:gsub("%x%x", function(p) return string.char(tonumber(p, 16)) end)) end

local function install()
    if cave then return true end
    if not (memory and memory.search_process and memory.allocate_codecave and memory.hex) then status = "this Sider has no memory tools"; return false end
    local anchor = num(memory.search_process(ANCHOR))
    if not anchor or anchor - ANCHOR_RVA ~= BASE then status = "not the game build this was measured on"; return false end
    local site = BASE + SITE_RVA
    local cur = rd(site, #SITE)
    if cur ~= SITE then
        -- ours from before a module reload: the jump leads to a block with our magic and our code
        local stub = cur and cur:sub(1, #JUMP) == JUMP and rd(site + #JUMP, 8)
        local to = stub and tonumber(memory.unpack("u64", stub))
        local at = to and to % 0x1000 == CODE and (to - CODE)      -- only a jump to offset 0x100 of a page can be ours; then its header is in the same page and safe to read
        if at and rd(at + MAGIC_AT, #MAGIC) == MAGIC and rd(at + CODE, #HOOK_HEX / 2) == code() then cave = at; status = "recording (taken over)"; return true end
        status = "the routine is already hooked by another mod: nothing done"
        return false
    end
    local at = num(memory.allocate_codecave(SIZE))
    if not at or at <= 0x10000 then status = "no memory for the recorder"; return false end
    memory.write(at, string.rep("\0", SIZE))
    memory.write(at + RESUME, memory.pack("u64", site + #SITE))
    memory.write(at + CODE, code())
    local tail = at + CODE + #HOOK_HEX / 2 - TAIL_LEN
    memory.write(at + NEXT, memory.pack("u64", tail))        -- after recording: our own tail. Technical Area's dismissal hook may put its stub here instead.
    memory.write(at + TAILF, memory.pack("u64", tail))
    memory.write(at + MAGIC_AT, MAGIC)
    w32(at + ENABLED, 1)
    local patch = JUMP .. memory.pack("u64", at + CODE)
    memory.write(site, patch .. string.rep("\x90", #SITE - #patch))
    if rd(site, #JUMP) ~= JUMP then memory.write(site, SITE); status = "could not patch the routine: original code put back"; return false end
    cave, seen, status = at, 0, "recording"
    log("ml_event_recorder: installed, recording screen exits to modules\\ml_events.log")
    return true
end

local function write_summary()
    local f = io.open(dir .. "ml_events_summary.txt", "w")
    if not f then return end
    f:write("name | times | flag values | screen classes (RVA of the vtable) | first marker\n")
    for _, name in ipairs(order) do
        local s = summary[name]
        local fl, vt = {}, {}
        for k in pairs(s.flags) do fl[#fl + 1] = tostring(k) end
        for k in pairs(s.vts) do vt[#vt + 1] = k end
        table.sort(fl); table.sort(vt)
        f:write(string.format("%s | %d | %s | %s | %s\n", name, s.n, table.concat(fl, ","), table.concat(vt, ","), s.mark))
    end
    f:close()
end

local function poll()
    if not cave then return end
    local count = u32(cave + COUNT)
    if count == seen then return end
    if count - seen > NREC then seen = count - NREC end          -- the ring went round: the oldest are lost
    local f = io.open(dir .. "ml_events.log", "a")
    while seen < count do
        local r = rd(cave + RING + (seen % NREC) * REC, REC)
        if r then
            local lo, hi = tonumber(memory.unpack("u32", r:sub(1, 4))), tonumber(memory.unpack("u32", r:sub(5, 8)))
            local vt = string.format("0x%X", hi * 4294967296 + lo - BASE)
            local olo, ohi = tonumber(memory.unpack("u32", r:sub(9, 12))), tonumber(memory.unpack("u32", r:sub(13, 16)))
            local obj = string.format("0x%X%08X", ohi, olo)
            local flag = r:byte(17)
            local name = r:sub(25):match("^([^%z]*)") or ""
            if name == "" then name = "(empty)" end
            if f then f:write(string.format("%s | %d | %s | %d | %s | %s | %s\n", os.date("%Y-%m-%d %H:%M:%S"), seen, name, flag, vt, obj, marker)) end
            local s = summary[name]
            if not s then s = { n = 0, flags = {}, vts = {}, mark = marker }; summary[name] = s; order[#order + 1] = name end
            s.n = s.n + 1; s.flags[flag] = true; s.vts[vt] = true
            m.last = name
        end
        seen = seen + 1
    end
    if f then f:close() end
    write_summary()
end

local function tick()
    local now = os.time()
    if now == last_poll then return end
    last_poll = now
    poll()
end

function m.overlay_on(ctx)
    tick()
    local on = cave and u32(cave + ENABLED) == 1
    return string.format("ML event recorder %s | %s%s\n%d exits seen, %d different names | last: %s | marker: %s\n[R] recording on/off   [M] new marker   [C] clear summary",
        m.version, status, cave and (on and "" or " (paused)") or "", seen, #order, tostring(m.last or "-"), marker ~= "" and marker or "-")
end

local held = {}
function m.key_down(ctx, vkey)
    if held[vkey] then return end
    held[vkey] = true
    if vkey == 0x52 and cave then local on = u32(cave + ENABLED) == 1; w32(cave + ENABLED, on and 0 or 1)                 -- R
    elseif vkey == 0x4D then                                                                                              -- M
        mark_n = mark_n + 1; marker = "mark " .. mark_n
        local f = io.open(dir .. "ml_events.log", "a")
        if f then f:write(string.format("%s | ---- %s ----\n", os.date("%Y-%m-%d %H:%M:%S"), marker)); f:close() end
    elseif vkey == 0x43 then summary, order = {}, {}; write_summary() end                                                 -- C
end
function m.key_up(ctx, vkey) held[vkey] = nil end

function m.init(ctx)
    dir = ctx.sider_dir .. "modules\\"
    ctx.register("overlay_on", m.overlay_on)
    ctx.register("key_down", m.key_down)
    ctx.register("key_up", m.key_up)
    ctx.register("display_frame", tick)
    install()
    log("ml_event_recorder " .. m.version .. ": " .. status)
end

return m
