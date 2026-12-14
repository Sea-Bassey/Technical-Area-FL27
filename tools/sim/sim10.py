"""Ten seasons of Technical Area with nobody at the desk: the module runs under LuaJIT against a made-up league that plays
its matches, ages its players and opens its windows. Looks for Lua errors, files and screen state that only grow, and
figures that run away. Not the game: the transfer, budget and regen modules are stand-ins.
    python3 tools/sim/sim10.py [seasons] [seed]"""
import os, sys, time, datetime, random, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tests"))
from harness import Game

SEASONS = int(sys.argv[1]) if len(sys.argv) > 1 else 10
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 7
STRENGTH = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0     # our side's edge: 0 mid-table, + better, - worse
rng = random.Random(SEED)

WORLD = r'''
SIM = { tab = {}, clubs = {}, season = 2026 }
local NAMES = { "Arsenal FC", "Chelsea FC", "Liverpool FC", "Birmingham City", "Everton FC", "Fulham FC", "Aston Villa FC", "Leeds United", "Newcastle United", "Brighton",
    "Brentford FC", "Crystal Palace", "West Ham United", "Wolves", "Tottenham", "Manchester City", "Manchester United", "Nottingham Forest", "Sunderland AFC", "Burnley FC" }
local ids = { 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120 }
for i, id in ipairs(ids) do MOCK.clubs[id] = { name = NAMES[i], country = "England", lid = 17 }; SIM.clubs[#SIM.clubs + 1] = id end
function SIM.reset()
    SIM.tab = {}
    for _, id in ipairs(SIM.clubs) do SIM.tab[id] = { team_id = id, name = MOCK.clubs[id].name, team_name = MOCK.clubs[id].name, played = 0, won = 0, drawn = 0, lost = 0, goals_for = 0, goals_against = 0, points = 0, is_user = id == 107 } end
end
SIM.reset()
function SIM.sorted()
    local r = {}
    for _, id in ipairs(SIM.clubs) do r[#r + 1] = SIM.tab[id] end
    table.sort(r, function(a, b) if a.points ~= b.points then return a.points > b.points end local da, db = a.goals_for - a.goals_against, b.goals_for - b.goals_against; if da ~= db then return da > db end return a.team_id < b.team_id end)
    for i, x in ipairs(r) do x.position = i end
    return r
end
function SIM.result(h, a, hg, ag)
    local H, A = SIM.tab[h], SIM.tab[a]
    H.played, A.played = H.played + 1, A.played + 1
    H.goals_for, H.goals_against, A.goals_for, A.goals_against = H.goals_for + hg, H.goals_against + ag, A.goals_for + ag, A.goals_against + hg
    if hg > ag then H.won, A.lost, H.points = H.won + 1, A.lost + 1, H.points + 3 elseif hg < ag then A.won, H.lost, A.points = A.won + 1, H.lost + 1, A.points + 3 else H.drawn, A.drawn, H.points, A.points = H.drawn + 1, A.drawn + 1, H.points + 1, A.points + 1 end
end
local T = MOCK.T
T.league_table = function() local r = {}; for i, x in ipairs(SIM.sorted()) do local c = {}; for k, v in pairs(x) do c[k] = v end; r[i] = c end; return r end
T.leagues = function() return { { league_id = 17, name = "Premier League", country = "England", clubs = 20, is_user = true } } end
T.club_summary = function() local pos = 10; for _, x in ipairs(SIM.sorted()) do if x.team_id == 107 then pos = x.position end end
    return { name = "Aston Villa FC", league_position = pos, average_overall_best11 = 81.5, manager = "Unai Emery" } end
T.leaders = function(n) local rt, gl, as = {}, {}, {}
    for _, p in pairs(MOCK.players) do if p.team_id == 107 and p.total and p.total.apps > 0 then
        rt[#rt + 1] = { player_id = p.player_id, name = p.name, team_name = p.team_name, value = p.total.avg_rating }
        gl[#gl + 1] = { player_id = p.player_id, name = p.name, team_name = p.team_name, value = p.total.goals }
        as[#as + 1] = { player_id = p.player_id, name = p.name, team_name = p.team_name, value = p.total.assists } end end
    table.sort(rt, function(a, b) return a.value > b.value end); table.sort(gl, function(a, b) return a.value > b.value end); table.sort(as, function(a, b) return a.value > b.value end)
    return { rating = rt, goals = gl, assists = as } end
-- our match: the eleven best play, the scorers are forwards mostly
function SIM.played(us, them)
    local sq = {}
    for _, p in pairs(MOCK.players) do if p.team_id == 107 then sq[#sq + 1] = p end end
    table.sort(sq, function(a, b) if a.overall ~= b.overall then return a.overall > b.overall end return a.player_id < b.player_id end)
    for i, p in ipairs(sq) do
        p.total = p.total or { apps = 0, starts = 0, minutes = 0, goals = 0, assists = 0, avg_rating = 6.0 }
        if i <= 11 or (i <= 14 and (SIM.n or 0) % 3 == i % 3) then
            local t = p.total
            local r = 5.6 + ((p.player_id * 31 + (SIM.n or 0) * 17) % 20) / 10 + (us > them and 0.4 or us < them and -0.3 or 0)
            t.avg_rating = (t.avg_rating * t.apps + r) / (t.apps + 1)
            t.apps, t.starts, t.minutes = t.apps + 1, t.starts + (i <= 11 and 1 or 0), t.minutes + (i <= 11 and 90 or 25)
            p.apps = t.apps
        end
    end
    for g = 1, us do local p = sq[1 + ((SIM.n or 0) * 7 + g * 5) % 11]; if p.position == "GK" then p = sq[2] end; p.total.goals = p.total.goals + 1; p.goals = p.total.goals
        local q = sq[1 + ((SIM.n or 0) * 3 + g * 11) % 11]; q.total.assists = q.total.assists + 1 end
    SIM.n = (SIM.n or 0) + 1
end
function SIM.new_season(year)
    SIM.season = year; SIM.reset(); SIM.n = 0
    for _, p in pairs(MOCK.players) do
        p.age = (p.age or 25) + 1
        if p.age >= 36 then p.age = 19; p.overall = 68 + p.player_id % 8; p.potential = 80 + p.player_id % 9 end      -- he retires; a youngster takes the shirt
        if p.age <= 24 and p.overall < (p.potential or 80) then p.overall = p.overall + 1 elseif p.age >= 31 then p.overall = p.overall - 1 end
        p.total = { apps = 0, starts = 0, minutes = 0, goals = 0, assists = 0, avg_rating = 6.0 }; p.apps, p.goals, p.assists = 0, 0, 0
        local y = tonumber((p.contract_end or ""):sub(1, 4))
        if y and y <= year then p.contract_end = (year + 2 + p.player_id % 3) .. "-06-30" end
    end
    MOCK.budget = MOCK.budget + 30          -- the budget module's summer money
end
MOCK.B_status = function() local w = 0; for _, p in pairs(MOCK.players) do if p.team_id == 107 then w = w + (p.weekly_wage or 0) end end
    return w * 52 / 1e6 end
local Bst = MOCK.ctx("x").fl27.budget
local old = Bst.status
Bst.status = function() local s = old(); s.squad_salaries = MOCK.B_status(); s.expectation = "finish 8 of 20"; return s end
'''

def daterange(a, b):
    d = a
    while d <= b:
        yield d
        d += datetime.timedelta(days=1)

def main():
    t0 = time.time()
    g = Game(date="2026-07-01", window="2026-07-01 to 2026-08-31")
    g.L.execute(WORLD)
    L = g.L
    setfix = L.eval('function(js) MOCK.fixtures = js end')
    result = L.eval('function(h, a, hg, ag) SIM.result(h, a, hg, ag) end')
    played = L.eval('function(us, them) SIM.played(us, them) end')
    probe = L.eval('''function()
        local o = {}
        local d = TA_DEBUG_INBOX and TA_DEBUG_INBOX()
        o.inbox = d and d.list and #d.list or -1
        o.budget = MOCK.budget
        o.state = #tostring(MOCK.state or "")
        return o.inbox .. "|" .. string.format("%.2f", o.budget) .. "|" .. o.state end''')
    clubs = list(range(101, 121))
    errors, metrics, logs_seen, issues = [], [], 0, []
    g.open()
    fixtures = []          # python-side list of dicts for the season
    def push_fixtures():
        t = L.table()
        for i, fx in enumerate(fixtures, 1): t[i] = L.table_from(fx)
        setfix(t)
    start = datetime.date(2026, 7, 1)
    end = datetime.date(2026 + SEASONS, 6, 30)
    year = 2026
    for d in daterange(start, end):
        ds = d.isoformat()
        if d.month == 7 and d.day == 1:
            year = d.year
            if d != start: L.eval('function(y) SIM.new_season(y) end')(year)
            # 38 rounds, Saturdays from mid August; we play every round, the others are paired at random
            first = datetime.date(year, 8, 15)
            while first.weekday() != 5: first += datetime.timedelta(days=1)
            others = [c for c in clubs if c != 107]
            fixtures = []
            for r in range(38):
                opp = others[r % 19]; home = (r % 2 == 0)
                dd = first + datetime.timedelta(days=7 * r + (3 if r >= 20 and r % 6 == 0 else 0))
                fixtures.append({"date": dd.isoformat(), "home_id": 107 if home else opp, "away_id": opp if home else 107, "home": "Aston Villa FC" if home else NAMES[opp], "away": NAMES[opp] if home else "Aston Villa FC",
                                 "competition": "Premier League", "competition_kind": "league", "stage": "Matchday %d" % (r + 1), "is_home": home})
            push_fixtures()
        window = None
        if d.month in (7, 8): window = "%d-07-01 to %d-08-31" % (d.year, d.year)
        if d.month == 1: window = "%d-01-01 to %d-01-31" % (d.year, d.year)
        # yesterday's matches are in the table this morning
        for fx in fixtures:
            if fx["date"] == (d - datetime.timedelta(days=1)).isoformat() and "home_goals" not in fx:
                edge = STRENGTH + (0.25 if fx["is_home"] else -0.1)
                us = max(0, int(rng.gauss(1.4 + edge, 1.1) + 0.5)); them = max(0, int(rng.gauss(1.3 - edge * 0.5, 1.1) + 0.5))
                hg, ag = (us, them) if fx["is_home"] else (them, us)
                fx["home_goals"], fx["away_goals"], fx["score"] = hg, ag, "%d-%d" % (hg, ag)
                result(fx["home_id"], fx["away_id"], hg, ag); played(us, them)
                rest = [c for c in clubs if c not in (fx["home_id"], fx["away_id"])]; rng.shuffle(rest)
                for i in range(0, 18, 2): result(rest[i], rest[i + 1], max(0, int(rng.gauss(1.5, 1.2) + 0.5)), max(0, int(rng.gauss(1.2, 1.1) + 0.5)))
                push_fixtures()
        try:
            g.day(ds, window=window)
        except Exception as e:
            msg = str(e).split("\n")[0][:300]
            errors.append((ds, msg))
            if len([1 for x in errors if x[1] == msg]) > 3 and len(errors) > 40: break
        new = g.logs[logs_seen:]; logs_seen = len(g.logs)
        for ln in new:
            low = ln.lower()
            if "error" in low or "attempt to" in low or "traceback" in low or "nan" in low.split():
                issues.append((ds, ln[:260]))
        if d.day == 1:
            s = g.state(); p = probe().split("|")
            files = {f: os.path.getsize(os.path.join(g.dir, "modules", "technical_area", f)) for f in os.listdir(os.path.join(g.dir, "modules", "technical_area")) if f.endswith(".txt")}
            metrics.append({"date": ds, "inbox": int(p[0]), "budget": float(p[1]), "state": int(p[2]), "files": sum(files.values()), "biggest": max(files.items(), key=lambda kv: kv[1]) if files else ("", 0),
                            "board": s.get("mood.board", s.get("bd.conf", "")), "fans": s.get("mood.fans", ""), "rep": s.get("rep", s.get("car.rep", "")), "job": s.get("job.state", s.get("jb.state", "")),
                            "nstate": len(s), "secs": round(time.time() - t0, 1)})
    out = {"seasons": SEASONS, "seed": SEED, "strength": STRENGTH, "errors": errors, "issues": issues, "metrics": metrics, "seconds": round(time.time() - t0, 1), "dir": g.dir,
           "final_state_keys": sorted(g.state().keys())[:0]}
    json.dump(out, open("/tmp/sim10_%d_%s.json" % (SEED, STRENGTH), "w"), indent=1, default=str)
    print("days run to", metrics[-1]["date"] if metrics else "-", "| errors", len(errors), "| log issues", len(issues), "| secs", out["seconds"], "| dir", g.dir)
    return g, out

NAMES = {101: "Arsenal FC", 102: "Chelsea FC", 103: "Liverpool FC", 104: "Birmingham City", 105: "Everton FC", 106: "Fulham FC", 107: "Aston Villa FC", 108: "Leeds United", 109: "Newcastle United", 110: "Brighton",
         111: "Brentford FC", 112: "Crystal Palace", 113: "West Ham United", 114: "Wolves", 115: "Tottenham", 116: "Manchester City", 117: "Manchester United", 118: "Nottingham Forest", 119: "Sunderland AFC", 120: "Burnley FC"}
if __name__ == "__main__":
    main()
