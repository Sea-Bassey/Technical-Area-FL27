-- the game side, made up: sider's ctx, the transfer and budget modules, and ta.dll
MOCK = { date = "2026-11-18", window = nil, open = 0, scout = "", tactic = "", action = 0, action_pid = 0, state = "", reads = {},
         budget = 60, calls = {}, refuse = {} }
ffi = require("ffi")
do local o = io.open; io.open = function(p, mode) return o((tostring(p):gsub("\\", "/")), mode) end end      -- Windows paths on any system
do local r = os.rename; os.rename = function(a, b) return r((a:gsub("\\", "/")), (b:gsub("\\", "/"))) end; local d = os.remove; os.remove = function(a) return d((a:gsub("\\", "/"))) end end
local real_load = ffi.load
ffi.load = function(path)
    if not tostring(path):find("ta%.dll") then return real_load(path) end
    local function take(k, zero) return function() local v = MOCK[k]; MOCK[k] = zero; return v end end
    return {
        ta_version = function() return "mock" end, ta_error = function() return "" end, ta_hook_info = function() return "from sider's frame event (no hook), swap chain in dxgi.dll" end,
        ta_exe_size = function() return 461007872 end, ta_init = function() return 1 end, ta_attach = function() return 1 end, ta_frame = function() return 1 end,
        ta_block_pad_at = function() return 1 end, ta_block_kb_at = function() return 1 end, ta_set_allowed = function() end,
        ta_is_open = function() return MOCK.open end, ta_demo_playing = function() return MOCK.demo or 0 end, ta_home_panel = function(k, x, y, w, h) MOCK.hp = { k, x, y, w, h } end, ta_blocking = function() return 0 end,
        ta_want_player = function() return MOCK.want_player or 0 end, ta_want_club = function() return MOCK.want_club or 0 end, ta_want_league = function() return 0 end, ta_want_centre = function() return MOCK.want_centre or 0 end,
    ta_want_cmp = function(w) return (MOCK.want_cmp or {})[w + 1] or 0 end,
        ta_want_club_u21 = function() return 0 end, ta_want_comp = function() return 0 end,
        ta_set_state = function(s, n) MOCK.state = s end, ta_set_open = function(o) MOCK.open = o end,
        ta_take_read = function() return table.remove(MOCK.reads, 1) or 0 end, ta_cheats = function() return 0 end,
        ta_take_scout = function() if MOCK.lib_take then return MOCK.lib_take() end; local v = MOCK.scout; MOCK.scout = ""; return v end, ta_events_on = function() return 1 end, ta_snap_restore = function(k, d) MOCK.snap_calls = (MOCK.snap_calls or 0) + 1; return MOCK.snap_answer or "" end, ta_snap_same = function(k, d) MOCK.same_calls = (MOCK.same_calls or 0) + 1; return MOCK.same_answer or "" end, ta_snap_day = function(k, d) MOCK.snap_day = k .. "|" .. d end, ta_inbox_simple = function() return MOCK.simple or 0 end, ta_inbox_digest = function() return MOCK.digest or 1 end, ta_open_tab = function(t) MOCK.open = 1; MOCK.tab = t; return 1 end, ta_follow = function() return ";" end,
        ta_take_tactic = take("tactic", ""), ta_tactics_dry = function() return 0 end, ta_take_action = take("action", 0),
        ta_action_player = function() return MOCK.action_pid end, ta_want_search = function() return "" end,
    }
end

local POS = { "GK", "CB", "CB", "LB", "RB", "DMF", "CMF", "CMF", "AMF", "LWF", "RWF", "CF", "GK", "CB", "LB", "RB", "CMF", "CMF", "AMF", "LWF", "CF", "CF", "CB", "DMF" }
local NAMES = { "Emiliano Martinez", "Ezri Konsa", "Pau Torres", "Matteo Ruggeri", "Matty Cash", "Boubacar Kamara", "Youri Tielemans", "John McGinn", "Morgan Rogers", "Jadon Sancho",
    "Leon Bailey", "Ollie Watkins", "Marco Bizot", "Tyrone Mings", "Ian Maatsen", "Andres Garcia", "Amadou Onana", "Ross Barkley", "Emi Buendia", "Harvey Elliott", "Donyell Malen", "Evann Guessand", "Victor Lindelof", "Lamare Bogarde" }
MOCK.players = {}
MOCK.clubs = { [107] = { name = "Aston Villa FC", country = "England", lid = 17 }, [191] = { name = "SL Benfica", country = "Portugal", lid = 30 }, [101] = { name = "Arsenal FC", country = "England", lid = 17 },
    [102] = { name = "Chelsea FC", country = "England", lid = 17 }, [103] = { name = "Liverpool FC", country = "England", lid = 17 }, [104] = { name = "Birmingham City", country = "England", lid = 17 } }
for i, n in ipairs(NAMES) do
    MOCK.players[1000 + i] = { player_id = 1000 + i, name = n, position = POS[i], age = 21 + (i * 7) % 13, overall = 74 + (i * 5) % 12, team_id = 107, team_name = "Aston Villa FC",
        market_value = (10 + (i * 3) % 40) * 1e6, weekly_wage = 40000 + i * 3000, contract_end = (2027 + i % 4) .. "-06-30", squad_number = i, form = 2 + i % 3, injured_days = 0,
        nationality = "England", potential = 80 + i % 8, apps = 10, goals = i % 5, assists = i % 3 }
end
MOCK.players[133299] = { player_id = 133299, name = "Noni Madueke", position = "RWF", age = 24, overall = 83, team_id = 191, team_name = "SL Benfica", market_value = 50e6, weekly_wage = 80800,
    contract_end = "2029-06-30", nationality = "England", form = 3, injured_days = 0, potential = 87 }
MOCK.players[200001] = { player_id = 200001, name = "Free Man", position = "CMF", age = 29, overall = 76, team_id = 0, team_name = "", free_agent = true, market_value = 6e6, weekly_wage = 30000,
    contract_end = "", nationality = "Spain", form = 3, injured_days = 0, potential = 76 }
MOCK.players[300001] = { player_id = 300001, name = "Bukayo Saka", position = "RWF", age = 25, overall = 88, team_id = 101, team_name = "Arsenal FC", market_value = 120e6, weekly_wage = 250000,
    contract_end = "2030-06-30", nationality = "England", form = 3, injured_days = 0, potential = 90, release_clause = 150e6 }
local function copy(t) local c = {}; for k, v in pairs(t) do c[k] = v end; return c end
local function squad_of(cid) local r = {}; for _, p in pairs(MOCK.players) do if p.team_id == cid then r[#r + 1] = copy(p) end end; table.sort(r, function(a, b) return a.player_id < b.player_id end); return r end
local function note(name, ...) MOCK.calls[#MOCK.calls + 1] = { name, ... } end
local function move(name, fn)
    return function(...)
        note(name, ...)
        if MOCK.refuse[name] then return false, MOCK.refuse[name] end
        if (name == "buy_to_user" or name:find("^sell") or name:find("^loan")) and not MOCK.window then return false, "outside the transfer windows" end
        fn(...); return true, {}
    end
end
MOCK.results = {}
MOCK.fixtures = {
    { date = "2026-11-14", home_id = 102, away_id = 107, home = "Chelsea FC", away = "Aston Villa FC", competition = "English League", competition_kind = "league", stage = "Matchday 12", is_home = false, score = "1-2", home_goals = 1, away_goals = 2 },
    { date = "2026-11-21", home_id = 107, away_id = 104, home = "Aston Villa FC", away = "Birmingham City", competition = "English League", stage = "Matchday 13", is_home = true },
    { date = "2026-11-28", home_id = 101, away_id = 107, home = "Arsenal FC", away = "Aston Villa FC", competition = "English League", stage = "Matchday 14", is_home = false },
    { date = "2026-12-05", home_id = 107, away_id = 103, home = "Aston Villa FC", away = "Liverpool FC", competition = "English League", stage = "Matchday 15", is_home = true } }
local T = {
    version = 85,
    status = function() return { career_found = true, date = MOCK.date, career_key = MOCK.key or "107-TEST", human_team_id = MOCK.club or 107, between_jobs = MOCK.between, window = MOCK.window, paused = false, moves_planned = 0, moves_done = 0, calendar_stale = MOCK.stale } end,
    player = function(pid) local p = MOCK.players[pid]; return p and copy(p) or nil end,
    squad = function() return squad_of(107) end,
    club = function(id) local c = MOCK.clubs[id]; if not c then return nil end
        return { team_id = id, name = c.name, country = c.country, league_id = c.lid, average_overall_best11 = 80, budget = 50, squad = squad_of(id), coach_id = 266247 + id } end,
    league_table = function() local r = {}; local i = 0
        for _, id in ipairs({ 101, 103, 107, 102, 104 }) do i = i + 1; r[i] = { position = i, team_id = id, name = MOCK.clubs[id].name, team_name = MOCK.clubs[id].name, played = 12 + (MOCK.extra_played or 0), won = 8 - i, drawn = 2, lost = 2 + i, goals_for = 20 - i, goals_against = 8 + i, points = (8 - i) * 3 + 2, is_user = id == 107 } end
        return r end,
    leagues = function() return { { league_id = 17, name = "English League", country = "England", clubs = 5, is_user = true } } end,
    leaders = function() return {} end,
    club_summary = function() return { name = "Aston Villa FC", league_position = 3, average_overall_best11 = 81.5, manager = "Unai Emery" } end,
    fixtures = function(a, b) if b then return {} end
        local nx, last = {}, {}
        for _, r in ipairs(MOCK.fixtures) do if r.date >= MOCK.date then nx[#nx + 1] = r else last[#last + 1] = r end end
        return { next = nx, last = last } end,
    results = function() return MOCK.results end,
    competitions = function() return {} end,
    free_agents = function(q) local r = {}; for _, p in pairs(MOCK.players) do if p.free_agent then r[#r + 1] = copy(p) end end; return r end,
    loans = function() return {} end,
    sign_to_user = move("sign_to_user", function(pid) MOCK.players[pid].team_id = 107; MOCK.players[pid].team_name = "Aston Villa FC"; MOCK.players[pid].free_agent = nil end),
    buy_to_user = move("buy_to_user", function(pid) MOCK.players[pid].team_id = 107; MOCK.players[pid].team_name = "Aston Villa FC" end),
    sell_from_user = move("sell_from_user", function(pid, cid) MOCK.players[pid].team_id = cid; MOCK.players[pid].team_name = MOCK.clubs[cid] and MOCK.clubs[cid].name or "?" end),
    loan_from_user = move("loan_from_user", function() end), loan_to_user = move("loan_to_user", function() end),
    sign_result = function(pid) return { done = true, ok = true } end,
    set_manager_club = function(id) if MOCK.no_switch then return false, "not in a career" end; MOCK.setclub = id; return true, { from = 107, to = id, applies = "next day change" } end,
    cancel_manager_club = function() MOCK.setclub = nil; return true end,
    set_contract = move("set_contract", function(pid, wage) MOCK.players[pid].weekly_wage = wage end),
    set_squad_number = move("set_squad_number", function() end),
    set_unavailable = move("set_unavailable", function(pid, days) MOCK.hurt = (MOCK.hurt or 0) + 1 end),
    season_review = function() return MOCK.review end,
    set_playing_style = function(pid, name) MOCK.styles = MOCK.styles or {}; MOCK.styles[#MOCK.styles + 1] = { pid = pid, name = name }; return true end,
    training_step = function(pid, group, q) MOCK.steps = MOCK.steps or {}; MOCK.steps[#MOCK.steps + 1] = { pid = pid, group = group, q = q }; return true, { overall_before = 70, overall_after = 71, abilities = {} } end,
    set_form = move("set_form", function(pid, f) if MOCK.players[pid] then MOCK.players[pid].form = f end end),
}
MOCK.T = T
local B = {
    status = function() return { career_found = true, club = MOCK.club or 107, club_name = MOCK.club_name or "Aston Villa FC", transfer_budget = MOCK.budget, expectation = "finish 6 of 20", salary_budget = 120, wage_ceiling = 150, squad_salaries = MOCK.sal or 100, date = MOCK.date } end,
    set = function(k, v) note("budget.set", k, v); if k == "add_transfer" then MOCK.budget = MOCK.budget + v end; return true end,
}
MOCK.ctx = function(dir)
    MOCK.ctx_last = { sider_dir = dir, fl27 = { transfers = T, budget = B }, register = function(name, fn) if name == "display_frame" then MOCK.frame = fn end end }
    return MOCK.ctx_last
end

-- the game's memory, as far as the dismissal hook looks at it: a sparse byte store with the real bytes at the real places
do
    local M, B = {}, 0x140000000
    MOCK.mem = M
    local function poke(a, str) for i = 1, #str do M[a + i - 1] = str:byte(i) end end
    memory = {
        read = function(a, n) local t = {}; for i = 0, n - 1 do t[#t + 1] = string.char(M[a + i] or 0) end; return table.concat(t) end,
        write = function(a, str) poke(a, str) end,
        pack = function(f, v) local n, t = (f == "u64") and 8 or (f == "u16") and 2 or 4, {}; for i = 1, n do t[i] = string.char(v % 256); v = math.floor(v / 256) end; return table.concat(t) end,
        unpack = function(f, str) local v = 0; for i = #str, 1, -1 do v = v * 256 + str:byte(i) end; return v end,
        hex = function(a) return string.format("0x%x", a) end,
        search_process = function(pat)       -- as the game would: only where those bytes really are (the old budget anchor is not: the caps rewrite it)
            if MOCK.no_anchor then return nil end
            local a = B + 0x14B6A60
            for i = 1, #pat do if M[a + i - 1] ~= pat:byte(i) then return nil end end
            return a
        end,
        allocate_codecave = function(n) return n == 0x2000 and 0x7FD000000000 or 0x7FF000000000 end,
    }
    poke(B + 0xE42E60, "\x40\x57\x48\x83\xEC\x60\x48\xC7\x44\x24\x28\xFE\xFF\xFF\xFF")
    poke(B + 0x12F88E3, "\xE8\xE8\x31\xBB\xFF\x48\x8B\xC8\xE8\x70\x3B\xBB\xFF\xE8\x9B\x68\xBE\xFF")
    poke(B + 0x14B6A60, "\x48\x8B\x05\xA9\xF3\x24\x02\xC3"); poke(B + 0x1589B10, "\x40\x55\x56\x57\x41\x56\x48\x8D")
    poke(B + 0xEABAD0, "\x48\x83\xEC\x38\x48\xC7\x44\x24"); poke(B + 0xEAC460, "\x48\x89\x5C\x24\x18\x48\x89\x74")
    poke(B + 0xEDF190, "\x48\x8B\x05\xE1\xDA\x81\x02\xC3")
    -- as fl26caps leaves them in the GigaPack world
    poke(B + 0x12DE39F, "\x80\xBB\x7C\x5B\x25\x04\x01"); poke(B + 0x1589B3F, "\x48\x8D\xBE\x30\x52\x26\x04")
    -- the home screen's table of routines: 91 addresses in the code, the checked ones at their real values
    do
        local real = { [0] = 0x1FA0F90, [3] = 0xB850F0, [5] = 0x1FA15A0, [22] = 0xE42F80, [70] = 0xE46B50, [90] = 0xB87650 }
        for i = 0, 90 do poke(B + 0x26AE818 + 8 * i, memory.pack("u64", B + (real[i] or (0xE30000 + i * 0x40)))) end
        for _, c in ipairs({ 0x2686690, 0x2684408, 0x268A638, 0x26B5230, 0x2688BC0 }) do poke(B + c + 8 * 70, memory.pack("u64", B + 0xE46B50)) end
    end
    -- the game calls routine number n of the home screen k times (what the stub would count), from one thread
    MOCK.home_frames = function(n, k)
        local c = 0x7FD000000000
        local a = c + 0x100 + 4 * n
        local v = memory.unpack("u32", memory.read(a, 4)) + k
        memory.write(a, memory.pack("u32", v)); memory.write(c + 0x300 + 4 * n, memory.pack("u32", 4242))
    end
    -- and takes an order, as the stub would
    MOCK.home_takes = function()
        local c = 0x7FD000000000
        if memory.unpack("u32", memory.read(c + 0x18, 4)) ~= 1 then return nil end
        memory.write(c + 0x18, memory.pack("u32", 0)); memory.write(c + 0x24, memory.pack("u32", memory.unpack("u32", memory.read(c + 0x24, 4)) + 1))
        local w = memory.read(c + 0x40, 16); return w:sub(1, (w:find("\0", 1, true) or 17) - 1), memory.unpack("u32", memory.read(c + 0x20, 4))
    end
    MOCK.game_dismisses = function() M[0x7FF000000000 + 0x58] = 1; M[0x7FF000000000 + 0x5C] = 1 end
end
