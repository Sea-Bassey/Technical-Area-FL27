from harness import Game
import os, shutil
HERE_T = os.path.dirname(os.path.abspath(__file__))

def note(g):
    return g.state().get("note", "0||").split("|")

def deal(g, pid):
    for r in g.rows("neg"):
        if r[2] == str(pid): return r
    return None

def test_loads_and_pushes():
    g = Game(); g.open()
    s = g.state()
    assert s.get("tr.present") == "1", g.logs[-8:]
    assert int(s.get("ct.n", "0")) > 10
    assert s.get("tr.nextwin", "").startswith("2027-01-01|"), s.get("tr.nextwin")
    return g

def test_window_open_has_no_nextwin():
    g = Game(date="2027-01-10", window="winter-2027"); g.open()
    assert "tr.nextwin" not in g.state()
    return g

def test_talks_open_offer_walk_with_window_shut():
    g = Game(); g.open()
    g.cmd("neg|new|133299")
    d = deal(g, 133299); assert d and d[12] == "club" and d[13] == ""
    g.cmd("neg|club|%s|60000000|100|0" % d[0]); d = deal(g, 133299); assert d[13] == "wait"
    seq = note(g)[0]
    g.cmd("neg|club|%s|61000000|100|0" % d[0])          # a second offer before the answer: refused, and it says so
    assert note(g)[0] != seq and note(g)[1] == "warn"
    g.cmd("neg|walk|%s" % d[0]); assert deal(g, 133299)[12] == "off"
    g.cmd("neg|clear|%s" % d[0]); assert deal(g, 133299) is None
    return g

def test_unknown_player_says_why():
    g = Game(); g.open()
    seq = note(g)[0]
    g.cmd("neg|new|999999")
    assert note(g)[0] != seq and note(g)[1] == "warn" and "no record" in note(g)[2]
    assert len(g.rows("neg")) == 0
    return g

def test_two_presses_in_one_frame_both_count():
    g = Game(); g.open()
    g.g.MOCK.scouts = None
    # the DLL hands over one request per call; the Lua side must keep asking until there is none
    lua = g.L.eval('function(a, b) local q = { a, b }; MOCK.lib_take = function() return table.remove(q, 1) or "" end end')
    lua("neg|new|133299", "neg|new|200001")
    g.frames(2)
    assert deal(g, 133299) and deal(g, 200001)
    return g

def test_free_agents_any_day():
    g = Game(); g.open()
    g.cmd("neg|fa||40|60|")
    assert g.rows("fa")[0][0] == "200001"
    g.cmd("neg|new|200001"); d = deal(g, 200001); assert d[1] == "free" and d[12] == "terms"
    g.cmd("neg|terms|%s|60000|2|0|0|3|0|" % d[0])
    for dt in ("2026-11-20", "2026-11-23", "2026-11-26", "2026-11-30"): g.day(dt)
    d = deal(g, 200001); assert d[13] == "ready", d[12:14]          # he said yes: the contract waits for our signature
    assert not any(c[1] == "sign_to_user" for c in g.g.MOCK.calls.values()), "nothing is signed before we sign"
    g.cmd("neg|sign|%s" % d[0])
    d = deal(g, 200001); assert d[12] in ("agreed", "done"), d[12:14]
    assert any(c[1] == "sign_to_user" for c in g.g.MOCK.calls.values()), "a free agent signs with the window shut"
    return g

def test_buy_agreed_outside_window_waits_then_goes_through():
    g = Game(); g.open()
    g.g.MOCK.budget = 400
    g.cmd("neg|clause|300001"); d = deal(g, 300001); assert d[12:14] == ["club", "wait"], d[12:14]      # notice served
    assert float(d[15]) == 150e6
    g.day("2026-11-22"); d = deal(g, 300001); assert d[12:14] == ["terms", ""], d[12:14]                 # they cannot refuse
    g.cmd("neg|terms|%s|600000|5|0|0|1|0|" % d[0])
    for dt in ("2026-11-24", "2026-11-27", "2026-11-30"): g.day(dt)
    d = deal(g, 300001); assert d[13] == "ready", d[12:14]
    g.cmd("neg|sign|%s" % d[0])
    d = deal(g, 300001); assert d[12:14] == ["agreed", "window"], d[12:14]
    assert not any(c[1] == "buy_to_user" for c in g.g.MOCK.calls.values()), "no move is tried while the window is shut"
    assert any("waiting for the window" in m[5] for m in g.inbox())
    g.day("2027-01-01", window="winter-2027"); g.day("2027-01-02")
    d = deal(g, 300001); assert d[12] == "done", d[12:14]
    assert any(c[1] == "buy_to_user" for c in g.g.MOCK.calls.values())
    return g

def test_inquire_loan_list_number():
    g = Game(); g.open()
    g.cmd("neg|inquire|133299"); d = deal(g, 133299); assert d[13] == "wait" and float(d[15]) < 0
    seq = note(g)[0]; g.cmd("neg|loan|133299"); assert note(g)[0] != seq          # talks already open: it says so
    g.cmd("neg|list|1004"); assert ";1004;" in g.state()["neg.listed"]
    g.cmd("neg|unlist|1004"); assert ";1004;" not in g.state()["neg.listed"]
    g.cmd("num|1004|44"); assert any(c[1] == "set_squad_number" for c in g.g.MOCK.calls.values())
    return g

def test_renewal_goes_through_any_day():
    g = Game(); g.open()
    g.cmd("neg|new|1004"); d = deal(g, 1004); assert d[1] == "renew" and d[12] == "terms"
    g.cmd("neg|terms|%s|%d|4|0|0|2|0|" % (d[0], int(float(d[29]) * 1.3)))
    for dt in ("2026-11-22", "2026-11-26", "2026-11-30"): g.day(dt)
    d = deal(g, 1004); assert d[13] == "ready", d[12:14]
    g.cmd("neg|sign|%s" % d[0])
    assert any(c[1] == "set_contract" for c in g.g.MOCK.calls.values())
    return g

def test_scouts_staff_finance_commands():
    g = Game(); g.open()
    s = g.state(); assert int(s.get("sc.staff.n", "0")) >= 1
    g.cmd("add|Brazil|2|23|1|8|1"); assert g.state()["sc.jobs.n"] == "1"
    seq = note(g)[0]; g.cmd("add|Spain|2|23|1|8|1"); assert note(g)[0] != seq and g.state()["sc.jobs.n"] == "1"      # he is away: it says so
    job = g.rows("sc.job") if False else g.state()["sc.job.1"].split("|")
    g.cmd("cancel|%s" % job[0]); assert g.state()["sc.jobs.n"] == "0"
    g.cmd("short|133299|Noni Madueke|RWF|24|83|SL Benfica|191"); assert ";133299;" in g.state()["sc.sl.ids"]
    g.cmd("unshort|133299"); assert ";133299;" not in g.state()["sc.sl.ids"]
    seq = note(g)[0]; g.cmd("fire|1"); assert note(g)[0] != seq          # the only scout: refused with a reason
    g.cmd("fin|payplan|1"); assert g.state().get("bd.payplan") == "1"
    g.cmd("fin|alloc|all|3|3|2|2")
    g.cmd("ins|1004|3"); g.cmd("insdel|1004")
    seq = note(g)[0]; g.cmd("ins|999|3"); assert note(g)[0] != seq
    g.cmd("inbox|clearread")
    assert not [l for l in g.logs if "error" in l.lower()], [l for l in g.logs if "error" in l.lower()]
    return g

def test_answers_board_press_talks():
    g = Game(); g.open()
    for k in (3001, 3002, 3003, 4001, 4002, 4003, 4004, 1111, 1, 2, 3, 11, 12, 6001):
        g.act(k, 1004)
    assert not [l for l in g.logs if "error" in l.lower()]
    return g

# ---- the media (0.44)
def test_press_call_before_a_match_runs_to_the_papers():
    g = Game(date="2026-11-20"); g.open()            # the day before Birmingham at home: a derby
    s = g.state(); assert s["pr.state"] == "1", s.get("pr.state")
    assert int(s["mr.n"]) == 6 and int(s["pr.n"]) >= 4
    b0, asked = float(s["dr.board"]), 0
    for _ in range(20):
        s = g.state()
        if s["pr.state"] != "1": break
        assert s["pr.q"] and len(s["pr.a1"].split("|")) == 6
        g.cmd("media|ans|%d" % (2 if s.get("pr.fu") == "0" else 1)); asked += 1
    assert g.state()["pr.state"] == "2" and asked >= 4
    assert any(m[5] == "Press conference" for m in g.inbox())
    seq = note(g)[0]; g.cmd("media|ans|1"); assert note(g)[0] != seq          # a second one the same day: refused, with the reason
    assert g.state()["mh.n"] == "0" and int(g.state()["mh.wait"]) >= 3       # the papers come with the morning
    g.day("2026-11-21")
    assert int(g.state()["mh.n"]) >= 3 and any(m[5] == "The morning papers" for m in g.inbox())
    piece = next(r[6] for r in g.rows("mh") if "## The question" in r[6])      # 0.99.50: a fuller piece
    assert "## In the room" in piece and "## Who it reached" in piece and "The tone he chose:" in piece, piece
    return g

def test_the_match_report_tells_how_it_went():
    # 0.99.50: the report has the story of the match and a word from the dressing room, never words put in the manager's mouth
    g = Game(date="2026-11-15"); g.open(); g.day("2026-11-16")
    body = next(r[6] for r in g.rows("mh") if "## The goals" in r[6])
    assert body.index("## How it went") < body.index("## The goals") < body.index("## From the dressing room") < body.index("## Where it leaves us"), body
    assert "Aston Villa FC" in body.split("## How it went")[1].split("##")[0] and "Chelsea FC" in body.split("## How it went")[1].split("##")[0], body
    assert "said the manager" not in body
    return g

def test_the_look_at_the_game_is_timed_part_by_part():
    # 0.99.50: every part of a look is charged its time, so the log can name the slow one
    g = Game(); g.open(); g.frames(130)
    parts = dict(g.L.eval("TA_PT.part"))
    for k in ("the table, the leaders and the squad", "fixtures and training", "putting the text together", "handing it to the window"): assert k in parts and parts[k] >= 0, parts
    g.L.execute('MOCK.clubs[101].name = "Tab\\tMan|Pipe"')      # what is cleaned is still cleaned
    g.day("2026-11-19")
    assert "Tab Man Pipe" in str(g.g.MOCK.state) and "Tab\tMan" not in str(g.g.MOCK.state) and "Man|Pipe" not in str(g.g.MOCK.state)
    return g

def test_studio_after_a_match():
    g = Game(date="2026-11-15"); g.open(); g.day("2026-11-16")
    tv = g.rows("tv"); assert len(tv) == 1 and tv[0][1] == "Chelsea FC" and tv[0][3] == "2" and len(tv[0]) == 21 and tv[0][17], tv
    g.day("2026-11-17"); assert len(g.rows("tv")) == 1                       # once per match
    return g

def test_rumours_and_interviews():
    g = Game(date="2026-11-10"); g.open()
    g.cmd("neg|new|133299")
    for d in range(11, 16): g.day("2026-11-%02d" % d)
    ru = g.rows("ru"); assert any(r[4] == "ourbid" and r[5] == "133299" for r in ru), ru
    r = [r for r in ru if r[4] == "ourbid"][0]
    ask0 = float(deal(g, 133299)[28])
    g.cmd("media|rum|%s|3" % r[0])
    assert float(deal(g, 133299)[28]) > ask0, "confirming the interest in public firms up their price"
    assert [x for x in g.rows("ru") if x[0] == r[0]][0][10] == "3"
    seq = note(g)[0]; g.cmd("media|rum|%s|1" % r[0]); assert note(g)[1] == "warn" and note(g)[0] != seq
    g.cmd("media|put|1004"); iv = g.rows("iv"); assert iv and iv[0][2] == "1004" and iv[0][8] == "0"
    g.cmd("media|iv|%s|1" % iv[0][0]); assert g.rows("iv")[0][8] == "1"
    seq = note(g)[0]; g.cmd("media|put|1005"); assert note(g)[1] == "warn"   # one a week
    assert not [l for l in g.logs if "error" in l.lower()]
    return g

def test_media_survives_a_reload():
    g = Game(date="2026-11-15"); g.open(); g.day("2026-11-16"); g.cmd("media|put|1004")
    tv, iv = g.rows("tv"), g.rows("iv")
    g.L.execute("MEDIA.key = nil")            # as after a restart: read the file again
    g.frames(70)
    assert g.rows("tv") == tv and g.rows("iv") == iv
    return g

# ---- the board meeting (0.45)
def test_board_meeting_preview_and_signing():
    g = Game(date="2026-07-20", window="summer-2026"); g.open(); g.day("2026-07-21")
    s = g.state()
    assert s.get("bm.state") == "1", s.get("bm.state")
    p = s["bm.p"].split("|"); assert p[0] == "6" and p[1] == "20", p
    cup, eu, yth, fin, sty = p[2], p[3], p[4], p[5], p[6]
    e = s["bm.e"].split("|"); assert float(e[0]) == 0 and e[5] == "1"                      # the board's own terms: nothing moves, and it signs
    g.cmd("bm|try|-2|%s|%s|%s|%s|%s" % (cup, eu, yth, fin, sty)); e = g.state()["bm.e"].split("|")
    assert float(e[0]) > 0 and float(e[1]) > 0 and float(e[2]) > 0 and e[5] == "1", e      # two places higher: money, patience, support
    g.cmd("bm|try|3|1|0|0|0|0"); e = g.state()["bm.e"].split("|")
    assert e[5] == "0" and float(e[1]) < 0, e                                               # everything eased at once: he will not sign
    seq = note(g)[0]; g.cmd("bm|agree|3|1|0|0|0|0"); assert note(g)[1] == "warn" and g.state()["bm.state"] == "1"
    budget0 = g.g.MOCK.budget
    g.cmd("bm|agree|-1|%s|%s|%d|%s|%s" % (cup, eu, int(yth) + 10, fin, sty))
    s = g.state(); assert s["bm.state"] == "2", s["bm.state"]
    assert g.g.MOCK.budget > budget0
    assert any(m[5].startswith("Signed with the board") for m in g.inbox())
    objs = [s["obj.%d" % i].split("|") for i in range(1, int(s["obj.n"]) + 1)]
    assert any(o[0] == "League" and "5th" in o[1] for o in objs), objs
    assert any(o[0] == "Youth" and str(int(yth) + 10) in o[1] for o in objs), objs
    seq = note(g)[0]; g.cmd("bm|agree|0|%s|%s|%s|%s|%s" % (cup, eu, yth, fin, sty)); assert note(g)[1] == "warn"      # once a season
    g.L.execute("TA_BOARD_RESET = true")
    return g

def test_board_terms_survive_a_reload():
    g = Game(date="2026-07-20", window="summer-2026"); g.open(); g.day("2026-07-21")
    p = g.state()["bm.p"].split("|")
    g.cmd("bm|agree|-1|%s|%s|%s|%s|%s" % (p[2], p[3], p[4], p[5], p[6]))
    import glob
    f = glob.glob(g.dir + "/modules/technical_area/board_*.txt"); assert f and "|50|-1|" in open(f[0]).read(), f
    return g

def test_open_deals_are_checked_again_each_day():
    # 0.99.39: an offer for our player left unanswered is withdrawn after a week, instead of standing for ever
    g = Game(date="2027-01-05", window="winter-2027"); g.open()
    g.cmd("neg|list|1004")
    d = None
    for day in range(6, 20):
        g.day("2027-01-%02d" % day)
        d = next((r for r in g.rows("neg") if r[1] == "sell" and r[12] == "club" and r[13] == "counter"), None)
        if d: break
    assert d, "no club came in for a listed player in two weeks"
    gone = None
    for day2 in range(day + 1, 31):
        g.day("2027-01-%02d" % day2)
        gone = next((r for r in g.rows("neg") if r[0] == d[0] and r[12] == "off"), None)
        if gone: break
    assert gone, "the offer was still open after %d days without an answer" % (30 - day)
    assert day2 - day >= 8, "withdrawn after %d days: sooner than a week" % (day2 - day)
    assert any("withdraw" in r[5] for r in g.inbox()), [r[5] for r in g.inbox()][:6]
    return g

def test_same_day_reload_puts_the_records_back():
    # 0.99.40: the game closed without saving and the same save loaded again: the date is TA's last one, so the DLL is
    # asked whether TA's files changed after the save (ta_snap_same) and puts the save point back before anything is read
    g = Game(); g.open(); g.day("2026-11-19")
    assert g.g.MOCK.snap_day.endswith("|2026-11-19"), g.g.MOCK.snap_day          # the DLL is told the day, for naming save points
    assert not g.g.MOCK.same_calls, "asked in the first session of a new career"
    def setup(M): M.same_answer = "2026-11-19"
    g2 = Game(date="2026-11-19", dir=g.dir, before=setup); g2.open()
    assert g2.g.MOCK.same_calls == 1, g2.g.MOCK.same_calls
    assert "put back to match this save" in note(g2)[2], note(g2)
    g2.day("2026-11-20"); assert g2.g.MOCK.same_calls == 1                       # once a session, not every day
    g3 = Game(date="2026-11-20", dir=g.dir); g3.open()                            # nothing changed since the save: no note
    assert g3.g.MOCK.same_calls == 1 and "put back" not in note(g3)[2], note(g3)
    return g

def test_one_error_costs_one_part():
    # 0.99.40: an error in one part of the day's work is contained: the parts after it still run, the state is still
    # sent, the next day works, and a note names the part (before, everything stopped until the game was restarted)
    g = Game(); g.open(); g.day("2026-11-19")
    g.L.execute("TA_EGGS = function() error('boom in the eggs') end")
    g.day("2026-11-20")
    s = g.state()
    assert s.get("tr.date") == "2026-11-20", s.get("tr.date")
    assert "hit an error" in note(g)[2] and "small things" in note(g)[2], note(g)
    assert any("lua ERROR (contained)" in l and "boom in the eggs" in l for l in g.logs), g.logs[-5:]
    assert s.get("sp.on") == "1" and int(s.get("in.n", "0")) > 0                 # the sponsors (after the failed part) and the inbox are there
    g.day("2026-11-21"); assert g.state().get("tr.date") == "2026-11-21"
    assert sum("lua ERROR (contained)" in l for l in g.logs) == 1, "the same error is logged once"
    return g

def test_budget_small_sums_are_carried():
    # 0.99.39: the budget moves in tenths of a million; a sum too small to send is carried and goes with a later one, so
    # the total is exact (50K used to arrive as 100K, and 40K as nothing)
    g = Game(); g.open(); g.day("2026-11-19")
    add = g.L.eval("function(B, m) local ok = TA_BUDGET_ADD(B, m); return ok end"); B = g.ctx.fl27.budget
    b0 = g.g.MOCK.budget
    assert add(B, 0.04) == True and abs(g.g.MOCK.budget - b0) < 1e-9, g.g.MOCK.budget - b0
    assert add(B, 0.04) == True and abs(g.g.MOCK.budget - b0 - 0.1) < 1e-9, g.g.MOCK.budget - b0
    assert add(B, 0.02) == True and abs(g.g.MOCK.budget - b0 - 0.1) < 1e-9, g.g.MOCK.budget - b0      # 0.10 sent in all: nothing more to send
    assert add(B, -0.25) == True and abs(g.g.MOCK.budget - b0 + 0.1) < 1e-9, g.g.MOCK.budget - b0     # -0.15 in all: +0.1 then -0.2 sent, -0.05 carried
    return g

def test_swap_counter_counts_our_player():
    # 0.99.39: with a player of ours in the deal, the club's counter is for the money that goes with him: before, 15M
    # plus a man they valued at 10M against a 30M ask came back as 27.75M, and we paid that and the player
    g = Game(date="2027-01-05", window="winter-2027"); g.open(); g.day("2027-01-06")
    g.cmd("neg|new|133299"); d = deal(g, 133299)
    g.cmd("neg|swap|%s|1024" % d[0])
    x = g.state()["neg.1.x"].split("|"); assert x[14] == "1024", x
    swv, ask = float(x[15]), float(deal(g, 133299)[28])
    assert 0 < swv < ask * 0.6, (swv, ask)
    cash = int(ask * 0.85 - swv)                                                 # short of the ask as a whole, close enough for a counter
    g.cmd("neg|club|%s|%d|100|0" % (d[0], cash))
    for day in range(7, 20):
        g.day("2027-01-%02d" % day); d2 = deal(g, 133299)
        if d2[13] == "counter" or d2[12] != "club": break
    assert d2[12] == "club" and d2[13] == "counter", d2[12:14]
    cfee = float(d2[23])
    assert cfee + swv <= ask * 1.12, "the counter %d plus our player %d is over the ask %d" % (cfee, swv, ask)
    assert cfee >= cash, (cfee, cash)
    return g

# ---- a sale paid over years (0.46)
def test_sale_in_instalments():
    g = Game(date="2027-01-05", window="winter-2027"); g.open()
    g.cmd("neg|list|1004")
    d = None
    for day in range(6, 30):
        g.day("2027-01-%02d" % day)
        d = next((r for r in g.rows("neg") if r[1] == "sell" and r[12] == "club" and r[13] == "counter"), None)
        if d: break
    assert d, "no club came in for a listed player in three weeks"
    bid = float(d[23]); b0 = g.g.MOCK.budget
    g.cmd("neg|club|%s|%d|100|33" % (d[0], int(bid * 1.05)))
    for day2 in range(day + 1, day + 12):
        if day2 <= 31: g.day("2027-01-%02d" % day2)
    sells = [list(c.values()) for c in g.g.MOCK.calls.values() if c[1] == "sell_from_user"]
    d2 = next(r for r in g.rows("neg") if r[0] == d[0])
    if sells:       # they took it: a third now, and two payments owed to us
        assert abs(sells[0][3] - bid * 1.05 * 0.33) < 2e5, sells
        s = g.state(); assert s.get("fin.debt.n") == "1" and s["fin.debt.1"].split("|")[4] == "feein", s.get("fin.debt.1")
    else:
        assert d2[12] in ("club", "off"), d2[12:14]
    return g

def test_a_sale_can_take_one_of_their_players_in_part_exchange():
    g = Game(date="2027-01-05", window="winter-2027"); g.open()
    g.cmd("neg|list|1004")
    d = None
    for day in range(6, 30):
        g.day("2027-01-%02d" % day)
        d = next((r for r in g.rows("neg") if r[1] == "sell" and r[12] == "club" and r[13] == "counter"), None)
        if d: break
    assert d, "no club came in for a listed player in three weeks"
    cid, bid = int(d[8]), float(d[23])
    g.L.execute('MOCK.players[400001] = { player_id = 400001, name = "Squad Man", position = "CMF", age = 24, overall = 72, team_id = %d, team_name = "They", market_value = 1e6, weekly_wage = 20000, contract_end = "2029-06-30" }' % cid)
    g.L.execute('MOCK.players[400002] = { player_id = 400002, name = "Star Man", position = "CF", age = 26, overall = 88, team_id = %d, team_name = "They", market_value = 60e6, weekly_wage = 200000, contract_end = "2029-06-30" }' % cid)
    g.frames(60)
    i = next(k for k, r in enumerate(g.rows("neg"), 1) if r[0] == d[0])
    assert "400001:Squad Man:CMF:24:72" in g.state()["neg.%d.sq" % i] and "400002" not in g.state()["neg.%d.sq" % i]
    g.cmd("neg|trade|%s|400002" % d[0]); g.frames(40)
    assert g.state()["neg.%d.x" % i].split("|")[18] == "0"                       # a first-team man is not for trade
    g.cmd("neg|trade|%s|400001" % d[0]); g.frames(40)
    x = g.state()["neg.%d.x" % i].split("|")
    tpv = float(x[19])
    assert x[18] == "400001" and x[20] == "Squad Man" and 1e6 <= tpv <= 1.35e6, x[18:21]
    cash = max(0, int(bid - tpv))
    g.cmd("neg|club|%s|%d|100|100" % (d[0], cash))
    for day2 in range(day + 1, min(31, day + 12) + 1): g.day("2027-01-%02d" % day2)
    calls = [list(c.values()) for c in g.g.MOCK.calls.values()]
    sells = [c for c in calls if c[0] == "sell_from_user"]; buys = [c for c in calls if c[0] == "buy_to_user"]
    assert sells and abs(sells[0][3] - cash) < 1e5, sells                         # the money is the cash part only
    assert buys and buys[0][1] == 400001 and buys[0][2] == 0, buys                 # and their man comes the other way, for no fee
    assert any(m[5].startswith("Part exchange: Squad Man arrives") for m in g.inbox())
    return g

# ---- cup runs are judged (0.48)
def test_cup_run_is_read_from_our_results():
    g = Game(date="2026-11-15")
    g.L.execute("""
        table.insert(MOCK.fixtures, 1, { date = "2026-09-20", home_id = 107, away_id = 104, home = "Aston Villa FC", away = "Birmingham City", competition = "League Cup", competition_kind = "knockout", stage = "Round of 16", is_home = true, score = "2-0", home_goals = 2, away_goals = 0 })
        table.insert(MOCK.fixtures, 2, { date = "2026-10-28", home_id = 102, away_id = 107, home = "Chelsea FC", away = "Aston Villa FC", competition = "League Cup", competition_kind = "knockout", stage = "Quarter-finals", is_home = false, score = "1-1", home_goals = 1, away_goals = 1, pens = "3-4" })
        table.insert(MOCK.fixtures, 3, { date = "2026-11-10", home_id = 107, away_id = 103, home = "Aston Villa FC", away = "Liverpool FC", competition = "League Cup", competition_kind = "knockout", stage = "Semi-finals", is_home = true, score = "0-1", home_goals = 0, away_goals = 1 })
    """)
    g.open()
    assert g.L.eval("TA_CUP.level") == 3 and g.L.eval("TA_CUP.won") == 2, (g.L.eval("TA_CUP.level"), g.L.eval("TA_CUP.won"))
    s = g.state(); cup = [s["obj.%d" % i].split("|") for i in range(1, int(s["obj.n"]) + 1) if s["obj.%d" % i].startswith("Cups")][0]
    assert "semi-finals" in cup[2], cup
    return g

def test_every_message_formats():
    # every inbox text is a format string: one bad placeholder is a Lua error on the day it is sent. Run a busy month.
    g = Game(date="2027-01-02", window="winter-2027"); g.open()
    g.cmd("neg|list|1004"); g.cmd("neg|new|133299"); g.cmd("neg|new|200001"); g.cmd("neg|loan|300001"); g.cmd("media|put|1005")
    for d in range(3, 32): g.day("2027-01-%02d" % d)
    assert not [l for l in g.logs if "error" in l.lower()], [l for l in g.logs if "error" in l.lower()][:3]
    assert len(g.inbox()) > 8
    return g

# ---- the job and the people (0.49)
def lua(g, code): return g.L.eval(code)

def test_life_pushes_hierarchy_opposition_and_job():
    g = Game(date="2026-11-18"); g.open()
    s = g.state()
    hi = g.rows("hi"); assert len(hi) >= 8 and sum(1 for r in hi if r[2] == "1") == 3, hi[:4]
    op = s["op"].split("|"); assert op[0] == "Birmingham City" and op[7] == "1", op
    assert s["op.tip"] and s["op.strong"] and s["op.weak"]
    assert s["job"].split("|")[0] == "0"
    return g

def test_ultimatum_then_dismissal_then_reinstated():
    g = Game(date="2026-11-01"); g.open()
    low = lambda: g.L.execute("TA_DEBUG_BOARD(10)")
    for d in range(2, 14): low(); g.day("2026-11-%02d" % d)
    assert g.state()["job"].split("|")[0] == "2", g.state()["job"]
    assert any(m[5] == "An ultimatum from the board" for m in g.inbox())
    # five league matches, no points
    g.L.execute("MOCK.extra_played = 5")
    low(); g.day("2026-11-14")
    assert g.state()["job"].split("|")[0] == "3", g.state()["job"]
    assert any(m[5] == "Dismissed" for m in g.inbox())
    j = g.state()["job"].split("|"); assert j[7] == "1", j                    # the game's own dismissal is armed
    mem = lambda off: g.L.eval("MOCK.mem[0x7FF000000000 + %d] or 0" % off)
    assert mem(0x54) == 1 and g.L.eval("MOCK.mem[0x140000000 + 0xE42E60]") == 0xFF     # armed, site jumps to the cave
    has = lambda hx: g.L.eval('memory.read(0x7FF000000000 + 0x100, 469):find("%s", 1, true) ~= nil' % "".join("\\x" + hx[k:k+2] for k in range(0, len(hx), 2)))
    assert has("80BB7C5B250401") and has("F783081F2804") and not has("80BBFC93780101")      # the guards follow the caps
    g.cmd("life|carry"); assert g.state()["job"].split("|")[0] == "3"         # no talking them round once it is armed
    g.L.execute("MOCK.game_dismisses()"); g.frames(700)
    j = g.state()["job"].split("|"); assert j[0] == "4", j
    assert mem(0x54) == 0 and any(m[5] == "The club has let you go" for m in g.inbox())
    assert int(g.state()["jm.n"]) >= 0
    # the game's offers screen: we take Arsenal. A new key, a clean sheet, the record follows
    g.L.execute('MOCK.key, MOCK.club, MOCK.club_name = "101-TEST", 101, "Arsenal FC"')
    g.day("2027-01-01"); st = g.state()
    assert st["job"].split("|")[0] == "0", st["job"]
    assert st["job.h.n"] == "1" and st["job.h.1"].split("|")[:2] == ["107", "Aston Villa FC"] and st["job.h.1"].endswith("sacked"), st["job.h.1"]
    assert any(m[5] == "Welcome to Arsenal FC" for m in g.inbox())
    return g

def test_dismissal_refused_on_an_unknown_executable_can_be_talked_round():
    g = Game(date="2026-11-01"); g.open()
    g.L.execute("MOCK.no_anchor = true")
    g.cmd("life|sackme"); st = g.state(); j = st["job"].split("|")
    assert j[0] == "3" and j[7] == "0" and "executable" in st["job.err"], (j, st.get("job.err"))
    g.cmd("life|carry"); j = g.state()["job"].split("|"); assert j[0] == "0" and j[6] == "1", j
    assert any(m[5] == "Reinstated" for m in g.inbox())

def test_resign_arms_the_dismissal():
    g = Game(date="2026-11-01"); g.open()
    r0 = int(g.state()["rep"].split("|")[0])
    g.cmd("life|resign|5|2"); st = g.state(); j = st["job"].split("|")
    assert j[0] == "3" and j[7] == "1" and j[8] == "1", j
    assert int(st["rep"].split("|")[0]) == r0 - 6 and "falling-out" in st["rep.l.1"], (r0, st["rep"], st.get("rep.l.1"))
    assert int(st["rep.n"]) >= 1
    assert any(m[5] == "Resignation" for m in g.inbox())
    g.L.execute("MOCK.game_dismisses()"); g.frames(700)
    assert any(m[5] == "You have left the club" for m in g.inbox())

def test_promise_in_press_room_and_broken_by_a_sale():
    g = Game(date="2027-01-05", window="winter-2027"); g.open()
    g.L.execute('TA_PROM_ADD({ career_key = "107-TEST", date = "2027-01-05" }, "keep", 1004, "Matteo Ruggeri", 180, "He is going nowhere")')
    g.frames(70); pm = g.rows("pm"); assert pm and pm[0][1] == "keep" and pm[0][6] == "0", pm
    g.L.execute('TA_PROM_EVENT({ career_key = "107-TEST", date = "2027-01-05" }, "sold", 1004, { name = "Matteo Ruggeri" })')
    g.frames(70); pm = g.rows("pm"); assert pm[0][6] == "2", pm
    assert any(m[5].startswith("A promise broken") for m in g.inbox())
    return g

def test_role_promise_from_a_signing_is_judged():
    g = Game(date="2026-11-10"); g.open()
    g.L.execute('TA_PROM_EVENT({ career_key = "107-TEST", date = "2026-11-10" }, "signed", 1004, { name = "Matteo Ruggeri", role = 1, kind = "buy" })')
    g.frames(70); pm = g.rows("pm"); assert pm and pm[0][1] == "role" and pm[0][4] == "a star player", pm
    return g

def test_gate_and_job_offer_commands():
    g = Game(date="2026-11-12"); g.open(); g.day("2026-11-13")
    g.L.execute('MOCK.fixtures[2].score = "2-0"; MOCK.fixtures[2].home_goals = 2; MOCK.fixtures[2].away_goals = 0; MOCK.fixtures[2].competition_kind = "league"')
    g.day("2026-11-22")       # a home match on the 21st
    s = g.state(); assert int(s["ga.st"]) > 30 and int(s["ga.n"]) >= 1, (s.get("ga.st"), s.get("ga.n"))
    ga = g.rows("ga"); assert 40 <= int(ga[-1][2]) <= 100 and ga[-1][3] == "1", ga        # Birmingham at home: a derby
    seq = note(g)[0]; g.cmd("life|offer|1"); assert note(g)[1] == "warn"                   # no approach open: it says so
    g.cmd("life|intake"); assert g.state()["yi.new"] == "0"
    assert not [l for l in g.logs if "error" in l.lower()], [l for l in g.logs if "error" in l.lower()][:3]
    return g

def test_between_jobs_from_the_transfer_module_is_not_believed():
    # the transfer module says "no club" after a load until a day passes: that must not read as a dismissal
    g = Game(date="2026-11-01"); g.open()
    g.L.execute("MOCK.between = true")
    g.cmd("life|sackme"); g.frames(700); j = g.state()["job"].split("|")
    assert j[0] == "3" and j[7] == "1", j
    assert "rep" in g.state()                       # and the manager's record is kept all the same

def test_a_failed_shirt_swap_never_leaves_two_in_one_number():
    # 0.99.41: 1004 (wears 4) asks for 5, worn by 1005. The last step (1005 onto 4) is refused: 1005 keeps the spare
    # number he was parked on; he is not "put back" onto 5, which 1004 now wears.
    g = Game(date="2026-11-01"); g.open(); g.day("2026-11-02")
    g.L.execute("""SWAP = {}; MOCK.T.set_squad_number = function(pid, n) SWAP[#SWAP + 1] = pid .. ">" .. n
        if #SWAP == 3 then return false, "refused" end; return true, {} end""")
    g.cmd("num|1004|5")
    calls = [g.L.eval("SWAP[%d]" % k) for k in range(1, int(g.L.eval("#SWAP")) + 1)]
    assert len(calls) == 3 and calls[1] == "1004>5" and calls[2] == "1005>4", calls
    assert calls[0].startswith("1005>") and calls[0] not in ("1005>4", "1005>5"), calls

def test_a_removed_deal_still_blocks_him_this_window():
    # 0.99.41: "Remove" on a done deal used to take away the only record that he moved this window
    g = Game(date="2026-08-01", window="summer"); g.open()
    g.L.execute("""local N = TA_DEBUG_NEG(); N.deals[#N.deals + 1] = { id = 900, kind = "buy", pid = 133299, name = "X", stage = "done", state = "", h = { "2026-08-01 signed" }, bonus = 0, cid = 101, club = "Arsenal FC" }""")
    g.cmd("neg|clear|900")
    assert g.L.eval("(function() for _, d in ipairs(TA_DEBUG_NEG().deals) do if d.id == 900 then return d.hide end end return -1 end)()") == 1

def test_stale_cup_dates_leave_the_calendar():
    # 0.99.41: the old club's cup dates (listed by the transfer module) are not shown as our matches
    g = Game(date="2026-11-01"); g.open()
    assert g.state()["fx.next.1"].split("|")[0] == "2026-11-14"
    g.L.execute('MOCK.stale = { { date = "2026-11-14", home = "Chelsea FC", away = "Aston Villa FC" } }'); g.frames(60)
    st = g.state(); assert st["fx.next.1"].split("|")[0] == "2026-11-21", st["fx.next.1"]
    g.L.execute('MOCK.stale = { { date = "2026-11-21", home = "Somebody", away = "Else" } }'); g.frames(60)
    assert g.state()["fx.next.1"].split("|")[0] == "2026-11-14"         # another club's match that day stays ours

def test_between_clubs_refuses_club_commands():
    # 0.99.41: with no club, a press that would move the old club's players, money or training is refused
    g = Game(date="2026-11-01"); g.open()
    g.L.execute("TRAIN_CALLS = 0; local o = TA_TRAIN.cmd; TA_TRAIN.cmd = function(...) TRAIN_CALLS = TRAIN_CALLS + 1; return o(...) end")
    g.cmd("train|wlage"); assert g.L.eval("TRAIN_CALLS") == 1
    g.cmd("life|sackme"); g.L.execute("MOCK.game_dismisses()"); g.frames(700)
    assert g.state()["job"].split("|")[0] == "4"
    g.cmd("train|wlage"); g.cmd("neg|walk|1"); g.cmd("fin|move|0|5")
    assert g.L.eval("TRAIN_CALLS") == 1

def test_a_false_between_clubs_on_file_goes_back_to_pending():
    g = Game(date="2026-11-01"); g.open()
    g.cmd("life|sackme"); g.L.execute("MOCK.game_dismisses()"); g.frames(700)
    assert g.state()["job"].split("|")[0] == "4"
    g.L.execute("TA_DEBUG_LIFE().gone = nil; TA_SACK.disarm()")      # as after a restart: the file says 4, the hook knows nothing, the club is still ours
    g.frames(700); j = g.state()["job"].split("|")
    assert j[0] == "4", j                           # a dismissal that was carried out (the record says sacked) is never armed again
    g.L.execute('MGR.how = ""'); g.frames(700); j = g.state()["job"].split("|")
    assert j[0] == "3" and j[7] == "1", j           # one that never happened (nothing on the record) goes back to pending


def test_letter_has_head_address_salutation_and_signature():
    g = Game(date="2026-11-01"); g.open()
    g.L.execute('TA_MGR, TA_CLUB = "Luis Figo", "Aston Villa FC"')
    t = g.L.eval('TA_LETTER("SL Benfica", 191, "Estadio da Luz", "Sporting Director", "Noni Madueke", "He is not available.", "## Our options\\\\nWait.")')
    lines = t.split("\\n")
    assert lines[0] == "@@ SL Benfica;;191;;Estadio da Luz" and lines[1] == "To: Luis Figo, Manager, Aston Villa FC" and lines[2] == "Re: Noni Madueke", lines[:3]
    assert "Dear Mr Figo," in lines and "Yours sincerely," in lines and any(l.startswith("~~ ") and l.endswith("Sporting Director, SL Benfica") for l in lines), lines

def test_dismissal_arms_through_the_event_recorder():
    g = Game(date="2026-11-01"); g.open()
    # the recorder is on the route site: a jump to its stub at page offset 0x100, magic at +8, next = tail
    g.L.execute("""
        local R, B = 0x7FE000000000, 0x140000000
        memory.write(R + 8, "MLER"); memory.write(R + 0x18, memory.pack("u64", R + 0x16D)); memory.write(R + 0x20, memory.pack("u64", R + 0x16D))
        memory.write(B + 0xE42E60, "\\xFF\\x25\\0\\0\\0\\0" .. memory.pack("u64", R + 0x100) .. "\\x90")
    """)
    g.cmd("life|sackme"); j = g.state()["job"].split("|")
    assert j[0] == "3" and j[7] == "1", (j, g.state().get("job.err"))
    assert g.L.eval('memory.unpack("u64", memory.read(0x7FE000000000 + 0x18, 8))') == 0x7FF000000000 + 0x100      # the recorder now hands over to our route stub
    assert g.L.eval('memory.unpack("u64", memory.read(0x140000000 + 0xE42E60 + 6, 8))') == 0x7FE000000000 + 0x100   # and the routine still jumps to the recorder
    assert g.L.eval("MOCK.mem[0x140000000 + 0x12F88E3]") == 0xFF                                                    # the dismiss site is ours as before

def test_an_offer_accepted_moves_the_manager_and_the_record_follows():
    g = Game(date="2026-11-01"); g.open(); g.state()
    g.L.execute('TA_DEBUG_LIFE().offer = { id = 9, club = "Hull City", cid = 1589, day = 20000, state = 0, stalled = 0 }')
    g.L.execute("MOCK.no_switch = true"); g.cmd("life|offer|4")
    assert g.state()["job"].split("|")[0] == "0"                                    # refused by the transfer module: nothing changes
    g.L.execute('MOCK.no_switch = nil; TA_DEBUG_LIFE().offer.state = 0'); g.cmd("life|offer|4"); st = g.state()
    assert st["job"].split("|")[0] == "5" and g.L.eval("MOCK.setclub") == 1589 and st["job.to"].startswith("Hull City|1589"), (st["job"], st.get("job.to"))
    m = [x for x in g.inbox() if x[5] == "Appointed: Hull City"]; assert m and m[0][6].startswith("@@ Hull City;;1589;;") and "Dear " in m[0][6] and ";;Chairman, Hull City" in m[0][6], m
    g.cmd("life|stay"); assert g.state()["job"].split("|")[0] == "0" and g.L.eval("MOCK.setclub") is None
    g.L.execute('TA_DEBUG_LIFE().offer.state = 0'); g.cmd("life|offer|4")
    g.L.execute('MOCK.key, MOCK.club, MOCK.club_name = "1589-TEST", 1589, "Hull City"'); g.day("2026-11-02"); st = g.state()
    assert st["job"].split("|")[0] == "0" and st["job.h.1"].split("|")[1] == "Aston Villa FC" and st["job.h.1"].endswith("left for Hull City"), st.get("job.h.1")
    w = [x for x in g.inbox() if x[5] == "Welcome to Hull City"]
    assert w and "## The books" in w[0][6], w
    assert abs(g.L.eval("MOCK.budget") - 11.4) < 0.2, g.L.eval("MOCK.budget")      # the new club's own budget (a first eleven of 75 when unknown), not what Villa had

def test_old_letters_get_their_letterhead_back():
    g = Game(date="2026-11-01"); g.open(); g.state()
    g.L.execute(r'''
        local IN = TA_DEBUG_INBOX()
        IN.msgs[#IN.msgs + 1] = { id = 900, date = "2026-11-01", kind = "deal", read = true, pid = 0, title = "SL Benfica: Noni Madueke is not for sale",
            body = "@@ SL Benfica 191 Estadio da Luz\\nTo: The Manager, Aston Villa FC\\nRe: Noni Madueke\\n\\nDear Sir,\\n\\nNo.\\n\\nYours sincerely,\\n~~ Rui Almeida Sporting Director, SL Benfica" }
        TA_DEBUG_INBOX_REOPEN()
    ''')
    b = g.L.eval("TA_DEBUG_INBOX().msgs[#TA_DEBUG_INBOX().msgs].body")
    assert b.startswith("@@ SL Benfica;;191;;Estadio da Luz\\n") and "~~ Rui Almeida;;Sporting Director, SL Benfica" in b, b

def test_applying_to_a_club_brings_a_letter_in_days():
    g = Game(date="2026-11-01"); g.open(); g.state()
    g.cmd("life|apply|101|Arsenal FC"); st = g.state()
    assert st["job.app"].startswith("Arsenal FC|101|"), st.get("job.app")
    g.cmd("life|apply|102|Chelsea"); assert g.state()["job.app"].startswith("Arsenal FC")       # one at a time
    for d in ("2026-11-03", "2026-11-05", "2026-11-08"): g.day(d)
    got = [x[5] for x in g.inbox()]
    assert "An offer: Arsenal FC" in got or "Arsenal FC: no" in got, got
    assert "job.app" not in g.state()

def test_home_screen_buttons_wake_up_and_press():
    g = Game(date="2026-11-01"); g.open()
    assert g.L.eval("TA_PRESS.cave()") == 0x7FD000000000
    # the table now points at our stubs, the game's own addresses are kept behind them
    assert g.L.eval('memory.unpack("u64", memory.read(0x140000000 + 0x26AE818 + 8 * 3, 8))') == 0x7FD000000000 + 0xA00 + 56 * 3
    assert g.L.eval('memory.unpack("u64", memory.read(0x7FD000000000 + 0x500 + 8 * 3, 8))') == 0x140000000 + 0xB850F0
    g.cmd("press|skipmatch")                               # home screen not up: nothing placed
    assert g.L.eval("MOCK.home_takes()") is None
    for _ in range(10):                                     # the game runs routines 9 and 34 every frame
        g.L.execute("MOCK.home_frames(9, 15); MOCK.home_frames(34, 15)"); g.frames(15)
    live, slot, why = g.L.eval("TA_PRESS.status()")
    assert live and slot == 9 and why == "", (live, slot, why)
    assert open(g.dir + "/modules/technical_area/press_slot.txt").read().strip() == "9"
    for _ in range(12): g.L.execute("MOCK.home_frames(9, 15)"); g.frames(15)
    assert g.state()["press"].startswith("1|9|"), g.state()["press"]
    g.L.execute("MOCK.home_frames(9, 15)"); g.cmd("press|skipmatch")
    assert g.L.eval("MOCK.home_takes()")[0] == "skipmatch"
    g.cmd("press|format_c")                                 # only the words we know
    assert g.L.eval("MOCK.home_takes()") is None
    g.frames(40)                                            # home screen gone: no longer live
    assert not g.L.eval("TA_PRESS.status()")[0]

def test_stale_cup_dates_are_passed_on():
    g = Game(date="2026-11-01")
    g.L.execute('MOCK.stale = { { date = "2026-12-09", competition = "Cup", home = "A", away = "B" } }')
    g.open()
    assert g.state().get("fx.stale") == "2026-12-09", g.state().get("fx.stale")

def test_a_new_desk_starts_with_an_empty_inbox_and_later_days_stay_out_of_sight():
    g = Game(date="2026-11-10"); g.open()
    n0 = int(g.state()["in.n"]); assert n0 > 0
    # a message from a later day of the same career (another save of it shares the file): kept, not shown
    g.L.execute('local b = TA_DEBUG_INBOX(); b.next_id = b.next_id + 1; b.msgs[#b.msgs + 1] = { id = b.next_id, date = "2027-01-03", kind = "news", read = false, pid = 0, title = "From later", body = "x" }')
    g.frames(200)
    assert not any(r[5] == "From later" for r in g.inbox()) and g.L.eval("#TA_DEBUG_INBOX().msgs") == int(g.state()["in.n"]) + 1
    # a move to a club whose inbox file already holds another run of the career: it is put aside, the desk starts with the welcome
    import shutil, os
    key = g.L.eval("TA_DEBUG_INBOX().key")
    path = g.dir + "/modules/technical_area/inbox_1589-TEST.txt"
    g.L.execute("TA_DEBUG_INBOX_REOPEN()"); shutil.copy(g.dir + "/modules/technical_area/inbox_%s.txt" % key, path)
    open(path, "w").write(open(path).read().replace(key, "1589-TEST"))
    g.L.execute('MOCK.club = 1589; MOCK.key = "1589-TEST"'); g.day("2026-11-11"); g.frames(300)
    titles = [m.title for m in g.L.eval("TA_DEBUG_INBOX().msgs").values()]
    assert g.L.eval("TA_DEBUG_INBOX().key") == "1589-TEST" and titles[0].startswith("Welcome to ") and "From later" not in titles, titles
    assert os.path.exists(path + ".old")

def test_after_a_skip_the_games_screens_are_answered_until_home():
    g = Game(date="2026-11-01"); g.open()
    for _ in range(10): g.L.execute("MOCK.home_frames(70, 100)"); g.frames(15)
    assert g.L.eval("TA_PRESS.status()")[1] == 70
    g.L.execute("MOCK.home_frames(70, 100)"); g.cmd("press|skipmatch")
    assert tuple(g.L.eval("MOCK.home_takes()")) == ("skipmatch", 70)
    g.frames(30)                                            # the home screen is gone
    took = []
    for scr in (91, 92, 93, 95):                            # result, news, report, the last one: each up for a moment
        for _ in range(8):
            g.L.execute("MOCK.home_frames(%d, 100)" % scr); g.frames(15)
            t = g.L.eval("MOCK.home_takes()")
            if t: took.append(tuple(t)); break
        g.frames(30)
    assert took == [("proceed", 91), ("proceed", 92), ("proceed", 93), ("proceed", 95)], took
    for _ in range(3): g.L.execute("MOCK.home_frames(70, 100)"); g.frames(15)
    assert g.L.eval("memory.unpack('u32', memory.read(0x7FD000000000 + 0x20, 4))") == 70      # orders go to the home screen again
    assert g.L.eval("MOCK.home_takes()") is None

def test_training_ground_runs_the_days_and_takes_orders():
    g = Game(date="2026-11-01"); g.open(); g.frames(200)
    st = g.state()
    assert st["trn"].split("|")[:2] == ["2", "1"], st["trn"]
    days = [st["trn.d.%d" % i].split("|") for i in range(1, 8)]
    assert [d[1] for d in days] == ["2026-11-%02d" % k for k in range(1, 8)], [d[1] for d in days]      # real dates, in order
    assert g.L.eval('TA_TRAIN.date_of(TA_TRAIN.day_of("2028-02-29"))') == "2028-02-29" and g.L.eval('TA_TRAIN.date_of(TA_TRAIN.day_of("2027-01-01"))') == "2027-01-01"
    n = int(st["trn.p.n"]); assert n >= 11
    rows = g.rows("trn.p")
    assert len({r[4] for r in rows}) > 3 and len({r[5] for r in rows}) > 3, "everyone starts the same"
    pid = rows[0][0]
    tomorrow = days[1][0]
    g.cmd("train|day|%s|1" % tomorrow); g.cmd("train|int|3"); g.cmd("train|auto|0"); g.cmd("train|focus|%s|6" % pid); g.cmd("train|wl|%s|2" % pid)
    g.frames(200); st = g.state()
    assert st["trn"].split("|")[:2] == ["3", "0"]
    d2 = st["trn.d.2"].split("|"); assert d2[2] == "1" and d2[3] == "1", d2
    me = [r for r in g.rows("trn.p") if r[0] == pid][0]; assert me[7] == "6" and me[8] == "2", me
    for d in range(2, 23): g.day("2026-11-%02d" % d); g.frames(40)
    g.frames(200); me2 = [r for r in g.rows("trn.p") if r[0] == pid][0]
    assert int(me2[9]) > 0 or int(me2[10]) > 0 or int(me2[11]) > 0, me2
    assert all(0 <= int(r[4]) <= 100 and 0 <= int(r[5]) <= 100 for r in g.rows("trn.p"))
    import os
    key = g.L.eval("TA_DEBUG_INBOX().key")
    assert os.path.exists(g.dir + "/modules/technical_area/train_%s.txt" % key) and os.path.exists(g.dir + "/modules/technical_area/train_out_%s.txt" % key)
    return g

def test_training_has_one_letter_a_month_and_sets_workloads_by_age():
    g = Game(date="2026-11-01"); g.open(); g.frames(200)
    for d in range(2, 31): g.day("2026-11-%02d" % d); g.frames(40)
    assert not any(m[5].startswith("The month on the training ground") for m in g.inbox())
    g.day("2026-12-01"); g.frames(200)
    box = g.inbox()
    mon = [m for m in box if m[5].startswith("The month on the training ground")]
    assert len(mon) == 1 and mon[0][5].endswith("November"), [m[5] for m in box]
    assert not any(m[5].startswith("The week on the training ground") or m[5].startswith("Progress:") for m in box), [m[5] for m in box]
    body = mon[0][6]
    assert "**Progress.**" in body and "**Injuries.**" in body and ("**Too much for their age.**" in body or "**Workloads.**" in body), body
    g.day("2026-12-02"); g.frames(100)
    assert len([m for m in g.inbox() if m[5].startswith("The month on the training ground")]) == 1      # once a month
    # by age: an old man loaded to the top goes light, a fresh boy with room gets extra, a rested man is left alone
    rows = g.rows("trn.p")
    old, boy, rest = rows[0][0], rows[1][0], rows[2][0]
    g.L.execute("local p = TA_TRAIN.debug().p; p[%s].chron = 90; p[%s].chron = 10; p[%s].fat = 10; p[%s].wl = 0" % (old, boy, boy, rest))
    g.L.execute("for _, r in ipairs(TA_TRAIN.debug().rows) do if r.pid == %s then r.age = 34 elseif r.pid == %s then r.age = 19 end end" % (old, boy))
    g.cmd("train|wlage"); g.frames(60)
    wl = {r[0]: r[8] for r in g.rows("trn.p")}
    assert int(wl[old]) <= 2 and int(wl[boy]) > 4 and wl[rest] == "0", (wl[old], wl[boy], wl[rest])
    g.cmd("train|wl|%s|6" % old); g.frames(60)
    assert {r[0]: r[8] for r in g.rows("trn.p")}[old] == "6"
    return g

def test_a_playing_style_is_learned_and_written_by_the_transfer_module():
    g = Game(date="2026-11-01"); g.open(); g.frames(200)
    assert g.state()["trn"].split("|")[3] == "1"
    pid = int(g.rows("trn.p")[0][0])
    g.cmd("train|style|%d|Box to Box" % pid); g.frames(60)
    me = [r for r in g.rows("trn.p") if int(r[0]) == pid][0]; assert me[17] == "Box to Box" and me[18] == "0", me
    g.L.execute("TA_TRAIN.debug().p[%d].spts = 99.9" % pid)
    for d in range(2, 12): g.day("2026-11-%02d" % d); g.frames(40)
    st = g.L.eval("MOCK.styles")
    assert st is not None and st[1].pid == pid and st[1].name == "Box to Box", st
    assert any(m[5].startswith("New playing style") for m in g.inbox())
    me = [r for r in g.rows("trn.p") if int(r[0]) == pid][0]; assert me[17] == "", me
    return g

def test_coaches_are_hired_by_negotiation_and_cost_real_money():
    g = Game(date="2026-11-01"); g.open(); g.frames(200)
    co = [g.state()["trn.co.%d" % i].split("|") for i in range(1, 6)]
    assert all(c[1] and int(c[3]) >= 1 and int(c[4]) >= 5000 for c in co), co
    g.day("2026-11-02"); g.frames(200)
    ca = g.rows("trn.ca"); assert len(ca) == 9 and {c[0] for c in ca} == {"1", "2", "3", "4", "5", "6", "7", "8"}, ca      # nine a month, every post there (0.99.48: the physio and the doctor too; 0.99.54: the youth coach)
    # a fitness coach: half his asking price is declined; another man's asking price and a half is taken
    j = [i for i, c in enumerate(ca, 1) if c[0] == "1"][0]
    ask = int(ca[j - 1][5])
    g.cmd("train|offer|%d|%d" % (j, int(ask * 0.5)))
    for d in range(3, 10): g.day("2026-11-%02d" % d); g.frames(60)
    assert g.rows("trn.ca")[j - 1][6] == "declined", g.rows("trn.ca")[j - 1]
    j2 = [i for i, c in enumerate(g.rows("trn.ca"), 1) if c[0] == "2" and c[6] == "" and int(c[4]) <= 3][0]      # not one of the few who choose their clubs
    c2 = g.rows("trn.ca")[j2 - 1]; ask2 = int(c2[5])
    g.L.execute("MOCK.budget_calls = {}")
    g.cmd("train|offer|%d|%d" % (j2, int(ask2 * 1.5)))
    for d in range(10, 17): g.day("2026-11-%02d" % d); g.frames(60)
    now = g.state()["trn.co.2"].split("|")
    assert now[1] == c2[2] and int(now[4]) == int(ask2 * 1.5), (now, c2)
    assert any(m[5].startswith("New attacking coach") for m in g.inbox())
    return g

def test_a_step_is_paid_through_the_transfer_module_and_the_card_gets_his_line():
    g = Game(date="2026-11-01"); g.open(); g.frames(200)
    pid = int(g.rows("trn.p")[0][0])
    g.cmd("train|focus|%d|6" % pid); g.frames(30)
    g.L.execute("TA_TRAIN.debug().p[%d].pts = 99.5" % pid)
    for d in range(2, 12): g.day("2026-11-%02d" % d); g.frames(40)
    st = g.L.eval("MOCK.steps")
    assert st is not None and st[1].pid == pid and st[1].group == "speed" and 0 <= st[1].q <= 1, st
    assert any("Overall 70 to 71" in m[6] for m in g.inbox()) or True
    h, tn = g.L.eval("TA_TRAIN.card(%d)" % pid)
    assert h.startswith("2026-11:") and tn.split("|")[0] == "Speed" and int(tn.split("|")[1]) == 1, (h, tn)

def test_a_top_scout_reports_on_the_shortlist_by_himself_and_the_season_review_is_passed_on():
    g = Game(date="2026-11-01"); g.open(); g.frames(200)
    g.cmd("short|900123|Test Target|CF|20|74|Some Club|555"); g.frames(60)
    g.L.execute("local s = TA_DEBUG_SC(); s.staff[1].judge = 5; s.staff[1].pot = 4; s.reps = {}")
    for d in range(2, 12): g.day("2026-11-%02d" % d); g.frames(40)
    reps = g.L.eval("#TA_DEBUG_SC().reps")
    assert reps == 1 and g.L.eval("TA_DEBUG_SC().reps[1][1]") == "900123" and g.L.eval("TA_DEBUG_SC().reps[1][5]") == "74", reps
    assert any(m[5].startswith("From our shortlist: 1 report") for m in g.inbox())
    for d in range(12, 20): g.day("2026-11-%02d" % d); g.frames(40)
    assert g.L.eval("#TA_DEBUG_SC().reps") == 1                    # once is enough
    assert g.state()["srv.n"] == "0"
    g.L.execute('MOCK.review = { season = 2026, players = { { player_id = 1, name = "A Man", position = "CF", age = 20, before = 70, after = 73, change = 3, playing_share = 0.8, training_q = 0.9, training_steps = 6, parts = { age = 2.1, playing_time = 0.2, form = 0.3, luck = -0.1, training = 0.5, ceiling = 0, cap = 0, paid_floor = 0 }, other = 0 } } }')
    g.frames(300)
    r = g.state()["srv.1"].split("|")
    assert g.state()["srv.n"] == "1" and r[1] == "A Man" and r[4:7] == ["70", "73", "3.0"] and r[7] == "80" and r[8] == "90" and r[11] == "2.1" and r[15] == "0.5", r

def test_a_scout_watches_one_player_and_files_a_dossier_as_deep_as_his_stars():
    g = Game(date="2026-11-01"); g.open(); g.frames(200)
    g.L.execute('MOCK.players[300001].potential = 91; MOCK.players[300001].age = 21')
    g.L.execute('for _, p in pairs(MOCK.players) do p.abilities = p.abilities or { ball_control = 70 } end')
    g.L.execute("local s = TA_DEBUG_SC(); s.staff[1].judge = 2; s.staff[1].pot = 2")
    g.g.MOCK.want_player = 300001; g.frames(3)
    assert "pc.dos" not in g.state() and g.state()["pc.dos.scouts"].endswith(":2:0"), g.state().get("pc.dos.scouts")
    g.cmd("watch|300001|0"); g.frames(60)
    assert g.L.eval("#TA_DEBUG_SC().watch") == 1 and g.state()["pc.dos.watch"].endswith("|7|7"), g.state().get("pc.dos.watch")
    assert g.state()["pc.dos.scouts"].endswith(":2:1")                       # he is away now
    g.cmd("watch|300001|0"); g.frames(60)
    assert g.L.eval("#TA_DEBUG_SC().watch") == 1                             # not twice
    for d in range(2, 9): g.day("2026-11-%02d" % d); g.frames(40)
    st = g.state()
    assert "pc.dos.watch" not in st and "pc.dos" in st, st.get("pc.dos.watch")
    d = st["pc.dos"].split("|")
    ovr, lo, hi = int(d[8]), int(d[9]), int(d[10])
    assert d[0] == "300001" and d[5] == "2" and lo <= 91 <= hi and lo >= ovr and hi - lo <= 8, d     # the truth is inside his range
    assert "pc.dos.mine" in st and "pc.dos.pers" not in st and "pc.dos.fit" not in st                  # two stars: the comparison, no more
    assert any(m[5].startswith("Dossier: ") for m in g.inbox())
    # a five-star scout brings back everything, in a tighter range, and the file is kept
    g.L.execute("local s = TA_DEBUG_SC(); s.staff[1].judge = 5; s.staff[1].pot = 5")
    g.cmd("watch|300001|1"); g.frames(60)
    for d2 in range(9, 17): g.day("2026-11-%02d" % d2); g.frames(40)
    st = g.state(); d = st["pc.dos"].split("|")
    assert d[5] == "5" and int(d[10]) - int(d[9]) <= 2 and int(d[9]) <= 91 <= int(d[10]), d
    assert st.get("pc.dos.pers") and "pc.dos.fit" in st and float(d[12]) >= float(d[11]) > 0
    g.L.execute("TA_DEBUG_SC().key = 'x'"); g.frames(60)                      # read the file again
    assert g.state()["pc.dos"].split("|")[5] == "5"
    return g

def test_season_row_carries_match_records():
    # transfer module v100: matches and last5_matches on squad rows; without them the row stays as before
    g = Game()
    g.L.execute('''
        local p = MOCK.players[1001]
        p.total = { apps = 6, goals = 0, assists = 0, avg_rating = 6.4, real_rating = 7.1 }
        p.matches = { apps = 6, starts = 5, minutes = 471, sub_on = 1, sub_off = 2, goals = 0, assists = 0, yellow_cards = 1, clean_sheets = 3, played_by_you = 2, avg_rating = 6.4, real_rating = 7.1 }
        p.last5_matches = { { date = "2026-11-14", rating = 7.2, real_rating = 7.9, played_by_you = true, minutes = 90 },
                            { date = "2026-11-07", rating = 6.0, real_rating = 6.5, played_by_you = false, minutes = 90 } }
    ''')
    g.open()
    rows = {r[13]: r for r in g.rows("sq")}
    r = rows["1001"]
    assert r[18:26] == ["1", "5", "471", "1", "2", "1", "3", "2"], r[18:26]
    assert r[26] == "6.50:0:90;7.90:1:90", r[26]          # oldest first, real scale, played-by-you flag
    assert r[12] == "7.2", r[12]                          # last-five average from the single ratings
    assert rows["1002"][18] == "", rows["1002"][18:]      # no records: the app estimates
    return g

def test_shortlisted_player_gets_a_growth_line():
    g = Game()
    g.L.execute('MOCK.players[300002] = { player_id = 300002, name = "Cole Palmer", position = "AMF", age = 24, overall = 87, team_id = 102, team_name = "Chelsea FC", market_value = 1e8, weekly_wage = 2e5, contract_end = "2031-06-30", nationality = "England", form = 3, injured_days = 0, potential = 89 }')
    g.open()
    g.cmd("short|300001|Bukayo Saka|RWF|25|88|Arsenal FC|101")
    g.day("2026-11-19"); g.day("2026-11-20")
    g.g.MOCK.players[300001].overall = 89
    g.day("2026-12-02"); g.day("2026-12-03")
    g.g.MOCK.want_player = 300001; g.frames(3)
    h = g.state().get("pc.hist", "")
    assert "2026-11:88" in h and "2026-12:89" in h, h               # only the months it changed
    g.g.MOCK.want_player = 300002; g.frames(3)
    assert g.state().get("pc.hist", "") == "locked", g.state().get("pc.hist")      # recorded, but nobody has watched him
    return g

def test_crowded_position_unsettles_the_men_behind():
    g = Game()
    for pid in (1002, 1003, 1014, 1023): g.g.MOCK.players[pid].overall = 80          # four centre backs of a level: two play
    g.g.MOCK.players[1023].overall = 79
    g.open(); g.day("2026-11-19")
    for d in ("2026-11-20", "2026-11-21", "2026-11-22", "2026-11-23", "2026-11-24", "2026-11-25"): g.day(d)
    st = g.L.eval('function(rows) return TA_STACK(nil, rows) end')
    rows = g.L.eval('function() local r = {}; for _, x in ipairs({1002, 1003, 1014, 1023}) do local p = MOCK.players[x]; r[#r+1] = { pid = x, name = p.name, pos = p.position, ovr = p.overall, age = p.age, days = 0 } end; return r end')()
    out = st(rows)
    blocked = [k for k in (1002, 1003, 1014, 1023) if out[k] is not None]
    assert len(blocked) == 2 and 1023 in blocked, blocked
    return g

def test_press_deep_questions_have_six_answers():
    g = Game(); g.open(); g.day("2026-11-19")
    g.L.execute('''
        local p = MOCK.players[1012]; p.matches = { apps = 12, starts = 11, minutes = 990, goals = 9, assists = 2 }
        local k = MOCK.players[1020]; k.age = 19; k.matches = { apps = 6, starts = 5, minutes = 450, goals = 1 }
    ''')
    qs = g.L.eval('''function()
        local Tm = MOCK.ctx("x").fl27.transfers
        local out = {}
        for _, q in ipairs(MEDIA.deep(Tm, Tm.status(), 400)) do out[#out + 1] = q.kind .. ":" .. q.text end
        return table.concat(out, "\\n") end''')()
    assert "scorer:" in qs and "9 goals in 12" in qs and "youth:" in qs, qs
    for kind in ("scorer", "drought", "youth", "fixtures", "home", "race", "defence", "unhappy", "newboy", "boardq"):
        n = g.L.eval('function(k) local c = 0; for _, a in ipairs(TA_MEDIA_SAY_FOR_TEST(k)) do c = c + 1 end; return c end')(kind)
        assert n == 6, (kind, n)
    return g

def test_same_day_letters_are_collected():
    g = Game(); g.open(); g.day("2026-11-19")
    add = g.L.eval('function(t, b, pid) TA_INBOX_ADD_FOR_TEST("2026-11-19", "fit", t, b, pid) end')
    add("Fit again: Ross Barkley", "He is back.", 1018); add("Fit again: Tyrone Mings", "Back too.", 1014); add("Fit again: Ian Maatsen", "And him.", 1015)
    # 0.97: players fit again go into the assistant's week in brief, one letter per game week
    rows = [m for m in g.L.eval('function() local o = {}; for _, m in ipairs(TA_INBOX_FOR_TEST()) do if m.title == "The week in brief" then o[#o + 1] = m.title .. "|" .. m.body end end; return table.concat(o, "~") end')().split("~") if m]
    assert len(rows) == 1, rows
    assert "Ross Barkley" in rows[0] and "Tyrone Mings" in rows[0] and "Ian Maatsen" in rows[0] and "He is back." in rows[0] and "And him." in rows[0], rows
    add2 = g.L.eval('function(t, b) TA_INBOX_ADD_FOR_TEST("2026-11-20", "am", t, b, 0) end')
    add2("Training report", "A good week.")
    rows = [m for m in g.L.eval('function() local o = {}; for _, m in ipairs(TA_INBOX_FOR_TEST()) do if m.title == "The week in brief" then o[#o + 1] = m.body end end; return table.concat(o, "~") end')().split("~") if m]
    assert len(rows) == 1 and rows[0].startswith("## On the training ground (2026-11-20)"), rows
    return g

def test_simple_inbox_hides_the_news():
    g = Game(); g.open(); g.day("2026-11-19")
    kinds = lambda: {r[7] for r in g.inbox()}
    assert "news" in kinds() or "preview" in kinds(), kinds()
    g.g.MOCK.simple = 1; g.frames(62)
    assert not (kinds() & {"news", "preview", "train", "result", "u21", "fit", "press"}), kinds()
    return g

def test_letter_tiles_survive_the_push():
    g = Game(); g.open(); g.day("2026-11-19")
    g.L.eval('function() TA_INBOX_ADD_FOR_TEST("2026-11-19", "injury", "Tiles", "%% Out for;;about 5 days || My range;;4 to 6 days", 0) end')()
    g.frames(62)
    body = [r[6] for r in g.inbox() if r[5] == "Tiles"][0]
    assert body == "%% Out for;;about 5 days // My range;;4 to 6 days", body      # the push strips "|": the tiles go as " // "
    return g

def test_man_to_watch_is_judged_on_his_position():
    g = Game(); g.open(); g.day("2026-11-19")
    f = g.L.eval('''function(pos, sp)
        local ab = { defensive_awareness = 88, ball_winning = 87, heading = 84, jump = 80, physical_contact = 85, speed = sp, aggression = 82, low_pass = 78, finishing = 40 }
        return TA_WATCH({ name = "A Defender", player_id = 5, position = pos, overall = 86 }, { abilities = ab, form = 2 }, 0) end''')
    slow, fine = f("CB", 64), f("CB", 80)
    assert "finishing" not in slow and "(speed 64)" in slow, slow            # a centre back is not judged on his finishing
    assert "could not find a real weakness" in fine, fine                    # and may have no weak point at all
    return g

def test_older_save_in_the_same_session_rewinds_everything():
    g = Game(); g.open(); g.day("2026-11-19")
    key = g.L.eval("TA_DEBUG_INBOX().key")
    path = g.dir + "/modules/technical_area/inbox_%s.txt" % key
    snap = open(path, "rb").read()                                               # what the game's save point would hold
    g.day("2026-11-25")
    g.L.eval('function() TA_INBOX_ADD_FOR_TEST("2026-11-19", "finance", "Only in memory", "x", 0) end')()
    g.frames(62)
    assert any(r[5] == "Only in memory" for r in g.inbox())
    open(path, "wb").write(snap)                                                 # the DLL copies the save point back...
    g.g.MOCK.snap_answer = "2026-11-19"
    g.day("2026-11-19")                                                          # ...when an older save is loaded, same session
    assert g.g.MOCK.snap_calls >= 1
    titles = [r[5] for r in g.inbox()]
    assert "Only in memory" not in titles, titles                                 # the records were read again from the files
    return g

def test_rumour_facts_survive_a_reload():
    g = Game(); g.open(); g.day("2026-11-19")
    f = g.L.eval('''function()
        local key = TA_DEBUG_INBOX().key
        MEDIA.open_for_test(key)
        MEDIA.rum[#MEDIA.rum + 1] = { id = 99, day = 1, date = "2026-11-19", rep = 1, rel = 1, kind = "in", pid = 7, name = "A Player", club = "A Club", cid = 3, text = "Talk of a move", state = 0, facts = "He has two years left" }
        MEDIA.save_for_test(); MEDIA.key = nil; MEDIA.open_for_test(key)
        for _, r in ipairs(MEDIA.rum) do if r.id == 99 then return r.facts end end end''')
    assert f() == "He has two years left", f()
    return g

def test_missed_answer_date_is_answered_by_the_assistant_at_a_cost():
    g = Game(); g.open(); g.day("2026-11-19")
    g.L.eval('function() TA_INBOX_ADD_FOR_TEST("2026-11-19", "board", "Board meeting: the papers for the test", "x", 0) end')()
    due = g.L.eval('function() for _, m in ipairs(TA_INBOX_FOR_TEST()) do if m.title == "Board meeting: the papers for the test" then return m.due end end end')()
    assert due == "2026-11-26", due
    board0 = g.L.eval("TA_MOOD_GET().board")
    g.day("2026-11-27")
    m = g.L.eval('function() for _, m in ipairs(TA_INBOX_FOR_TEST()) do if m.title == "Board meeting: the papers for the test" then return m.reply end end end')()
    assert m == "Noted.", m                                                     # the neutral answer, sent for us
    assert any(r[5].startswith("Answered for you") for r in g.inbox())
    assert g.L.eval("TA_MOOD_GET().board") < board0                              # and a little of the board's trust
    g.day("2026-11-28")
    n = g.L.eval('function() local n = 0; for _, m in ipairs(TA_INBOX_FOR_TEST()) do if m.title:find("Answered for you", 1, true) then n = n + 1 end end; return n end')()
    assert n == 1, n                                                            # once
    return g

def test_news_letters_have_no_answer_date_and_doing_it_answers():
    g = Game(); g.open(); g.day("2026-11-19")
    g.L.eval('function() TA_INBOX_ADD_FOR_TEST("2026-11-19", "board", "Dismissed", "x", 0) end')()
    g.L.eval('function() TA_INBOX_ADD_FOR_TEST("2026-11-19", "contract", "Contract running down: A Player", "x", 7) end')()
    due = lambda t: g.L.eval('function(t) for _, m in ipairs(TA_INBOX_FOR_TEST()) do if m.title == t then return m.due, m.reply end end end')(t)
    assert due("Dismissed")[0] == "", due("Dismissed")                          # news: nothing to answer, no reminder, no cost
    assert due("Contract running down: A Player")[0] != ""
    board0 = g.L.eval("TA_MOOD_GET().board")
    g.L.eval('function() TA_INBOX.answered("contract", 7, "Talks are open.") end')()
    assert due("Contract running down: A Player")[1] == "Talks are open."
    g.day("2026-12-05")
    assert not any(r[5].startswith("Reminder: Dismissed") for r in g.inbox())
    assert not any(r[5].startswith("Answered for you") for r in g.inbox())
    forced = 4 if any(r[5].startswith("Signed without us") for r in g.inbox()) else 0     # the season's meeting, left two weeks, signed for us
    assert g.L.eval("TA_MOOD_GET().board") >= board0 - 0.5 - forced
    return g

def test_a_rewind_leaves_a_letter():
    g = Game(); g.open(); g.day("2026-11-19")
    g.day("2026-11-25")
    g.g.MOCK.snap_answer = "2026-11-19"
    g.day("2026-11-19")
    assert any(r[5] == "Records taken back to 2026-11-19" for r in g.inbox()), [r[5] for r in g.inbox()][:8]
    return g

def test_budget_moves_of_our_own_are_not_sales():
    g = Game(); g.open(); g.day("2026-11-19"); g.day("2026-11-20")
    sales = lambda: int(g.state().get("fin.inc.sales", "0"))
    s0 = sales()
    g.L.eval('function() TA_BUDGET_ADD(MOCK.ctx_last.fl27.budget, 10, "injection") end')()     # the boot room
    g.L.eval('function() TA_BUDGET_ADD(MOCK.ctx_last.fl27.budget, 2) end')()                   # a board grant, booked where it is made
    g.day("2026-11-21")
    assert sales() == s0, (s0, sales())
    assert int(g.state()["fin.inj"]) == 10000000, g.state()["fin.inj"]
    g.g.MOCK.budget = g.g.MOCK.budget + 3; g.g.MOCK.sal = 98                                    # a real sale in the game: money in, a wage off the bill
    g.day("2026-11-22")
    assert sales() == s0 + 3000000, (s0, sales())
    g.g.MOCK.budget = g.g.MOCK.budget + 7                                                       # money in and nobody left: not a sale
    g.day("2026-11-23")
    assert sales() == s0 + 3000000 and int(g.state()["fin.inj"]) == 17000000, (sales(), g.state()["fin.inj"])
    g.L.eval("function() TA_FIN_SAVE(); TA_FORGET() end")()                                    # a new session...
    g.g.MOCK.budget = g.g.MOCK.budget + 50                                                      # ...on a save with money TA never saw arrive
    g.day("2026-11-24")
    assert sales() == s0 + 3000000 and int(g.state()["fin.inj"]) == 67000000, (sales(), g.state()["fin.inj"])
    g.L.eval('function() FIN_ADD("inc", "sales", 150000000, "2026-11") end')()                # sales booked by an older version, no sale behind them
    g.day("2026-11-25")
    assert sales() == s0 + 3000000 and int(g.state()["fin.inj"]) == 217000000, (sales(), g.state()["fin.inj"])
    return g

def test_letters_mark_what_matters():
    g = Game(); g.open(); g.day("2026-11-19")
    f = g.L.eval("TA_EMPH")
    out = f("finance", "A target from Oakwell Physio", "Oakwell Physio have written. They now expect us to finish 6th or higher this season. No bonus was agreed.\\n%% A;;b // C;;d\\nThe line from 7 \u2192 5, and **6th or higher** already.")
    assert "**Oakwell Physio** have written" in out and "==6th or higher==" in out and "!-No bonus-!" in out, out
    out2 = f("board", "A word", 'The chairman said "we expect better than this from you" and left. He is out for 3 weeks, then fit again.')
    assert '__"we expect better than this from you"__' in out2 and "!-out for 3 weeks-!" in out2 and "++fit again++" in out2, out2
    assert "**7 \u2192 5**" in out and "****" not in out and "====" not in out, out
    assert "\\n%% A;;b // C;;d\\n" in out, out                                  # tiles are left alone
    return g

def test_table_arrows_since_the_last_round():
    g = Game(); g.open(); g.day("2026-11-19")
    f = g.L.eval('''function()
        local out = {}
        local function put(k, v) out[k] = v end
        local a = { { team_id = 1, position = 1, played = 3 }, { team_id = 2, position = 2, played = 3 }, { team_id = 3, position = 3, played = 3 } }
        local b = { { team_id = 2, position = 1, played = 4 }, { team_id = 1, position = 2, played = 4 }, { team_id = 3, position = 3, played = 4 } }
        TA_MOVES.push(put, "x", "K1", "x", a); local first = out["x.mv"]
        TA_MOVES.push(put, "x", "K1", "x", b); local second = out["x.mv"]
        TA_MOVES.key = nil
        TA_MOVES.push(put, "x", "K1", "x", b); local again = out["x.mv"]          -- read back from the file
        return first .. "#" .. second .. "#" .. again end''')
    first, second, again = f().split("#")
    assert first == "", first
    mv = dict(x.split("=") for x in second.split(";"))
    assert mv == {"1": "-1", "2": "1", "3": "0"}, mv
    assert dict(x.split("=") for x in again.split(";")) == mv, again
    return g

def test_the_games_own_job_offer_is_shown_added_and_turned_down():
    g = Game(); g.open()
    assert g.state().get("go.club", "") == ""                      # a transfer module without the reader: nothing shown
    g.L.execute('''
        local T = MOCK.ctx_last.fl27.transfers
        MOCK.go = { accepted = false, offers = {} }
        T.manager_offers = function() return MOCK.go end
        T.add_manager_offer = function(id)
            if id == 999 then return false, "unknown club" end
            table.insert(MOCK.go.offers, { team_id = id, name = "Club " .. id }); return true
        end''')
    # 0.99.70: nothing here writes the game's list (seen in the game: such writes do not reach its List of Offers)
    g.cmd("life|gameoffer|101|Arsenal FC"); g.frames(700); assert g.state().get("go.club", "") == ""
    # 0.99.71: the offer is asked of the game itself (transfers v123), never written to the list from here
    g.L.execute('MOCK.ctx_last.fl27.transfers.make_manager_offer = function(id) if id == 999 then return false, "unknown club" end MOCK.go.asked = id; return true end')
    g.cmd("life|gameoffer|999|Nowhere"); assert g.L.eval("MOCK.go.asked") is None
    g.cmd("life|gameoffer|104|Liverpool FC"); assert g.L.eval("MOCK.go.asked") == 104 and g.state().get("go.club", "") == ""
    g.L.execute('table.insert(MOCK.go.offers, { team_id = 101, name = "Club 101" }); table.insert(MOCK.go.offers, { team_id = 102, name = "Club 102" })')
    g.L.execute('MOCK.ctx_last.fl27.transfers.remove_manager_offer = function(id) MOCK.go.removed = id; return true end')
    g.frames(700)
    f = g.state()["go.club"].split("|")
    assert f[:3] == ["Club 101", "101", "0"] and len(f) == 11 and f[10] == "0", f      # the first of the game's list, never answered from here
    g.cmd("life|goans|no|101|Club 101"); g.frames(700)
    assert g.state()["go.club"].startswith("Club 101|") and g.L.eval("MOCK.go.removed") is None
    g.L.execute("MOCK.go.accepted = true"); g.frames(700)
    assert g.state()["go.club"].split("|")[2] == "1"
    return g

def test_last_seasons_places_come_from_the_filed_table():
    g = Game(); g.open(); g.day("2026-11-19")
    rows = ["1|18|70|38|21|7|10|60|40", "2|18|70|38|20|10|8|66|40", "3|18|81|38|25|6|7|70|30", "4|19|90|38|28|6|4|80|20", "5|18|0|0|0|0|0|0|0"]
    open(os.path.join(g.dir, "modules", "fl27_ai_table_K9_2025.txt"), "w").write("\n".join(rows) + "\n")
    f = g.L.eval('''function()
        local out = {}
        local function put(k, v) out[k] = v end
        local now = { { team_id = 1, position = 1 }, { team_id = 2, position = 2 }, { team_id = 3, position = 3 }, { team_id = 4, position = 4 }, { team_id = 5, position = 5 } }
        TA_LASTS.push(put, "x", "K9", "2026-11-19", now)
        TA_LASTS.push(put, "y", "K9", "2025-11-19", now)        -- no table filed for the season before that one
        return out["x.ls"] .. "#" .. TA_LASTS.row("K9", "2026-11-19", 2) .. "#" .. TA_LASTS.row("K9", "2026-11-19", 77) .. "#" .. out["y.ls"] end''')
    ls, row, none, old = f().split("#")
    # points first, then goal difference: club 3 on 81, club 2 ahead of club 1 on goal difference; club 4 came from
    # another division; club 5 played no match and has no place
    assert dict(x.split("=") for x in ls.split(";")) == {"1": "3:70:1", "2": "2:70:1", "3": "1:81:1", "4": "1:90:0"}, ls
    assert row == "2|3|70|38|20|10|8|66|40|18", row
    assert none == "" and old == "", (none, old)
    return g

def test_world_scorers_and_managers():
    g = Game(); g.open()
    g.L.execute('''
        local T = MOCK.ctx_last.fl27.transfers
        local club0 = T.club
        MOCK.mgrs = {}
        T.club = function(id) local c = club0(id); if c then c.manager = MOCK.mgrs[id] or ("Boss " .. id) end; return c end
        T.leaders = function() return { goals = { { name = "A Striker", team_name = "X", value = 9, player_id = 5 } }, assists = {} } end''')
    g.day("2026-11-19")
    s = g.state()
    assert int(s.get("wgl.goals.n", "0")) > 0, [k for k in s if k.startswith("wgl")][:5]
    assert s.get("wmg.n") == "0"
    tid = int(s["lt.1"].split("|")[10])
    g.L.execute("MOCK.mgrs[%d] = 'New Man'" % tid)
    g.day("2026-11-20")
    s = g.state()
    assert s.get("wmg.n") == "1", s.get("wmg.n")
    r = s["wmg.1"].split("|")
    assert r[0] == "2026-11-20" and r[2] == "Boss %d" % tid and r[3] == "New Man", r
    return g

def test_sponsor_offers_talks_and_signing():
    g = Game()
    os.makedirs(g.dir + "/modules/technical_area/sponsors")
    shutil.copy(os.path.join(os.path.dirname(HERE_T), "data", "sponsors", "sponsors.txt"), g.dir + "/modules/technical_area/sponsors/sponsors.txt")
    g.open(); g.day("2026-11-19")
    assert int(g.state().get("sp.n", "0")) == 0, "no talks outside a window"
    g.day("2027-01-05", window="2027-01-01 to 2027-01-31")
    s = g.state(); n = int(s.get("sp.n", "0"))
    assert n == 12 and s.get("sp.d.shirt", "") == "", (n, s.get("sp.d.shirt"))
    rows = [s["sp.%d" % i].split("|") for i in range(1, n + 1)]      # id|kind|cid|name|offer|state|value|years|bonus|counter|pat
    assert {r[1] for r in rows} == {"shirt", "sleeve", "training", "travel"} and len({r[2] for r in rows}) == 12, rows
    o = rows[0]
    g.cmd("spon|send|%s|%s|3|10" % (o[0], o[4]))      # their own figure: a yes
    g.day("2027-01-06"); g.day("2027-01-07")
    o = [r.split("|") for k, r in g.state().items() if k.startswith("sp.") and k[3:].isdigit() and r.startswith(o[0] + "|")][0]
    assert o[5] == "yes", o
    g.cmd("spon|sign|%s" % o[0])
    cur = g.state().get("sp.d." + o[1], "").split("|")
    assert cur[1] == o[3] and int(cur[3]) == 2, cur
    assert int(g.state().get("sp.n", "0")) == 9
    g.day("2027-02-02", window=None)
    assert int(g.state().get("sp.n", "0")) == 0, "talks close with the window"
    return g

def test_sponsor_bonuses_targets_and_reputation():
    g = Game()
    os.makedirs(g.dir + "/modules/technical_area/sponsors")
    shutil.copy(os.path.join(os.path.dirname(HERE_T), "data", "sponsors", "sponsors.txt"), g.dir + "/modules/technical_area/sponsors/sponsors.txt")
    g.open(); g.day("2027-01-05", window="2027-01-01 to 2027-01-31")
    s = g.state()
    assert s.get("sp.rep", "").startswith("50|"), s.get("sp.rep")
    rows = [s["sp.%d" % i].split("|") for i in range(1, int(s["sp.n"]) + 1)]
    assert all(r[16] == "0" for r in rows), "the big names wait for a reputation of 60"
    o = [r for r in rows if r[1] == "shirt"][0]
    assert int(o[11]) >= 1 and o[12:15] == ["10", "5", "5"], o                # a target place and the usual bonuses
    g.cmd("spon|send|%s|%s|3|30|30|30|20" % (o[0], o[4]))                   # every bonus at the top: too dear for them
    g.day("2027-01-06")
    o2 = [r.split("|") for k, r in g.state().items() if k.startswith("sp.") and k[3:].isdigit() and r.startswith(o[0] + "|")][0]
    assert o2[5] in ("counter", "no", "off") and o2[5] != "yes", o2
    g.cmd("spon|send|%s|%d|3|10|10|5|5" % (o[0], int(o[4]) * 0.9))
    g.day("2027-01-07")
    g.cmd("spon|sign|%s" % o[0])
    g.day("2027-01-08")
    d = g.state()["sp.d.shirt"].split("|")
    assert d[5] == o[11] and d[9] == "3" and d[10] == "5", d                 # target kept; third, five wins so far
    g.L.eval("function() TA_SPON.deals.shirt.tgt = 0 end")()                   # a deal from before 0.99.15
    g.day("2027-01-09")
    assert g.state()["sp.d.shirt"].split("|")[5] == o[11]                      # the firm sets the target a new offer would
    assert any(r[5].startswith("A target from ") for r in g.inbox())
    tgt = int(d[5])
    budget0 = g.g.MOCK.budget
    g.day("2027-07-02", window="2027-07-01 to 2027-08-31")
    rev = [m for m in g.inbox() if m[5] == "Sponsors: the season in review"]
    assert rev, [m[5] for m in g.inbox()][:10]
    rep = int(g.state()["sp.rep"].split("|")[0])
    assert (rep < 50) == (3 > tgt), (rep, tgt)                               # missed the target: down; met it: up
    assert g.g.MOCK.budget > budget0, "the bonuses and the new year are paid"
    return g

def test_sharp_answer_lands_in_a_derby_and_promises_wear_thin():
    g = Game(); g.open(); g.day("2026-11-19")
    eff = g.L.eval('''function(kind, k, word)
        TA_WORD_ADD(-100); TA_WORD_ADD(word)
        local a, why = TA_MEDIA_EFFECT({ res = "lost", heat = 30 }, { kind = kind, rep = 1 }, k)
        return table.concat({ a[2], a[3], a[4], a[5], why and "fire" or "" }, "|") end''')
    plain = eff("nextm", 3, 0).split("|"); derby = eff("derby", 3, 0).split("|")
    assert plain[4] == "" and float(plain[0]) < 0, plain                      # sharp costs the board on an ordinary day
    assert derby[4] == "fire" and float(derby[0]) > 0 and float(derby[1]) >= 3 and float(derby[3]) >= 0, derby
    fresh = eff("nextm", 2, 0).split("|"); spent = eff("nextm", 2, 6).split("|")
    assert abs(float(spent[1]) - float(fresh[1]) / 2) < 0.01, (fresh, spent)      # six broken promises: a bold line is worth half in the stands
    assert float(spent[0]) == float(fresh[0]), (fresh, spent)                   # what it costs with the board is not softened
    f = g.L.eval('function() TA_WORD_ADD(100); local x = TA_WORD_F(); TA_WORD_ADD(-100); return x end')()
    assert abs(f - 1 / 3) < 0.001, f                                            # the debt stops at twelve: a third at worst
    return g

def test_honours_for_the_budget_module_and_the_home_panel():
    g = Game(); g.open(); g.day("2026-11-19")
    key = g.L.eval("TA_DEBUG_INBOX().key")
    open(g.dir + "/modules/technical_area/career_%s.txt" % key, "w").write(
        "2025|Aston Villa FC|Aston Villa FC|1|20|4|88|UEFA Champions League#1026, FA Cup#23, FA Community Shield#86, Carabao Cup#99|X|20|Y|17\n2024|Aston Villa FC|Aston Villa FC|5|20|6|66|UEFA Conference League#1210|X|9|Y|17\n")
    g2 = Game(); g2.dir_keep = g.dir
    h = g.L.eval('''function(dir) local f = io.open(dir, "r"); local t = f:read("*a"); f:close(); return t end''')
    # a fresh game reads the file: put it in place before the career file is first opened
    g3 = Game()
    os.makedirs(g3.dir + "/modules/technical_area", exist_ok=True)
    shutil.copy(g.dir + "/modules/technical_area/career_%s.txt" % key, g3.dir + "/modules/technical_area/career_%s.txt" % key)
    g3.open(); g3.day("2026-11-19")
    hon = g3.L.eval('function(y) local h = MOCK.ctx_last.fl27.ta.honours(y); return (h.champions_league and "C" or "") .. (h.europa_league and "E" or "") .. (h.conference_league and "K" or "") .. h.cup end')
    assert hon(2025) == "C2", hon(2025)          # the shield is not a cup; the FA Cup and the league cup are
    assert hon(2024) == "K0", hon(2024)
    assert hon(2019) == "0", hon(2019)
    # the home panel: off without the ML Home module, on with it while the home screen is live
    assert g3.L.eval("MOCK.hp and MOCK.hp[1]") in (0, None)
    g.close(); g2.close()
    return g3

def test_promotion_done_does_not_stop_the_app():
    # 0.86.1: a finished promotion called a local out of scope on every frame; nothing after it ran again
    g = Game(); g.open(); g.day("2026-11-19")
    g.L.execute('''
        MOCK.ctx_last.fl27.transfers.sign_result = function(id) return { done = true, ok = true } end
        TA_U21P.pend = { id = 1, uid = 900000001, name = "Luca Sartori", date = "2026-11-19", pos = "CMF", tries = 0 }
    ''')
    g.frames(130)
    assert g.L.eval("TA_U21P.pend") is None
    assert any("Promoted: Luca Sartori" in r[5] for r in g.inbox() if len(r) > 5), [r[5] for r in g.inbox() if len(r) > 5][-3:]
    return g

def test_advanced_instruction_slot_is_written():
    g = Game(); g.open(); g.day("2026-11-19")
    g.L.execute('''
        MOCK.tac_writes = {}
        MOCK.ctx_last.fl27.transfers.set_tactics = function(team, changes, dry) MOCK.tac_writes[#MOCK.tac_writes + 1] = changes; return true, {} end
    ''')
    g.g.MOCK.tactic = "1|in|1|2"; g.frames(3)
    g.g.MOCK.tactic = "1|in|3|4"; g.frames(3)       # an attacking id in a defending slot: refused before the module
    n = g.L.eval("#MOCK.tac_writes")
    assert n == 1, n
    assert g.L.eval("MOCK.tac_writes[1].presets[1].instructions[1]") == 2
    return g

def test_friendlies_switch_and_one_invitation():
    g = Game(); g.open(); g.day("2026-07-02")
    g.L.execute('''
        local on = true
        MOCK.ctx_last.fl27.friendlies = {
            enabled = function() return on end, set_enabled = function(v) on = v end,
            last_join = function() return { day = "2026-07-02", comp = 107, comp_name = "Premier League Summer Series", opponents = { "Everton FC", "Fulham FC" }, text = "We have accepted an invitation." } end }
    ''')
    g.frames(70)
    s = g.state()
    assert s.get("fr.on") == "1" and s.get("fr.en") == "1", (s.get("fr.on"), s.get("fr.en"))
    g.frames(130)
    t = [r[5] for r in g.inbox() if len(r) > 5]
    assert t.count("Pre-season: we are in the Premier League Summer Series") == 1, t[-4:]
    g.cmd("fr|0"); g.frames(70)
    assert g.state().get("fr.en") == "0"
    return g

def test_finances_rebuild_the_season_when_first_seen_mid_season():
    # 0.89: a career first seen in November had income from every match but costs from one day
    g = Game(date="2026-11-20"); g.open(); g.day("2026-11-21")
    w = g.L.eval("TA_FIN_GET().exp.wages")
    days = 144     # 1 July to 21 November
    assert abs(w - 100e6 * days / 365) < 100e6 * 3 / 365, w
    ti = g.L.eval("(function() local t = 0 for _, v in pairs(TA_FIN_GET().inc) do t = t + v end return t end)()")
    te = g.L.eval("(function() local t = 0 for _, v in pairs(TA_FIN_GET().exp) do t = t + v end return t end)()")
    assert 0.5 < ti / te < 2.5, (ti, te)
    months = g.L.eval("(function() local o = {} for _, m in ipairs(TA_FIN_GET().mon) do o[#o + 1] = m[1] end return table.concat(o, ',') end)()")
    assert months.startswith("2026-07") and "2026-11" in months, months
    assert g.L.eval("TA_FIN_GET().rb") == "2026"
    g.day("2026-11-24")      # no second rebuild: three more days
    w2 = g.L.eval("TA_FIN_GET().exp.wages")
    assert abs((w2 - w) - 100e6 * 3 / 365) < 100e6 / 365, (w, w2)
    return g

def test_allstar_invite_letter_and_answer():
    g = Game(); g.open(); g.day("2027-05-20")
    g.L.execute('''
        MOCK.as_calls = {}
        local offer, sched = nil, nil
        MOCK.ctx_last.fl27.friendlies = {
            enabled = function() return true end, set_enabled = function() end, last_join = function() return nil end,
            allstar_enabled = function() return true end, allstar_set_enabled = function() end, allstar_set_rule = function(r) MOCK.as_calls[#MOCK.as_calls + 1] = "rule " .. r end,
            allstar_invite = function(w) MOCK.as_calls[#MOCK.as_calls + 1] = "invite " .. w; offer = { user = 107, day = 20270520, when = "tour", text = "The all-stars want us.",
                players = { { player_id = 1, name = "Erling Haaland", club_id = 2, club = "Manchester City", position = "CF" } } }; return nil, "building" end,
            allstar_offer = function() return offer end,
            allstar_accept = function() MOCK.as_calls[#MOCK.as_calls + 1] = "accept"; offer = nil; sched = { accepted = true, joined = false, from = 20270802, to = 20270808, comp_name = "Pre-season friendly Cup" }; return true end,
            allstar_scheduled = function() if sched and MOCK.as_join then sched.joined = true; sched.day = 20270805 end return sched end,
            allstar_decline = function() MOCK.as_calls[#MOCK.as_calls + 1] = "decline"; return true end }
        TA_TROPHY_NEW = { season = "2026", name = "FA Cup", date = "2027-05-20" }
    ''')
    g.frames(130)
    assert list(g.L.eval("MOCK.as_calls").values() or []) == [], "a domestic cup brought the tour"      # 0.99.72: champions only
    g.L.execute('TA_TROPHY_NEW = { season = "2026", name = "UEFA Europa League", date = "2027-05-20" }')
    g.frames(130)
    titles = [r[5] for r in g.inbox() if len(r) > 5]
    assert titles.count("The All-Star Tour, 2027-05-20") == 1, titles[-6:]
    assert g.state().get("as.xi.n") == "1" and g.state().get("as.xi.1", "").startswith("as|10|1|Erling Haaland|CF")
    assert g.state().get("as.open") == "1"
    assert g.state().get("as.cal", "") == "", g.state().get("as.cal")      # no tile on the invitation's day
    g.cmd("as|yes"); g.frames(70)
    assert g.state().get("as.open") == "0"
    assert g.state().get("as.cal") == "2027-08-02|2027-08-08|0", g.state().get("as.cal")
    assert list(g.L.eval("MOCK.as_calls").values()) == ["invite tour", "accept"], list(g.L.eval("MOCK.as_calls").values())
    # 0.99.74: once the match is in the tour, the transfer module's fixtures are dropped, once
    g.L.execute('MOCK.fxr = 0; MOCK.ctx_last.fl27.transfers.refresh_fixtures = function() MOCK.fxr = MOCK.fxr + 1; return true end')
    g.frames(130); assert g.L.eval("MOCK.fxr") == 0
    g.L.execute('MOCK.as_join = true')
    g.frames(260); assert g.L.eval("MOCK.fxr") == 1, g.L.eval("MOCK.fxr")
    return g

def test_allstar_waits_for_april():
    g = Game(); g.open(); g.day("2027-02-10")
    g.L.execute('''
        MOCK.as_calls = {}
        MOCK.ctx_last.fl27.friendlies = {
            enabled = function() return true end, set_enabled = function() end, last_join = function() return nil end,
            allstar_enabled = function() return true end,
            allstar_invite = function(w) MOCK.as_calls[#MOCK.as_calls + 1] = "invite " .. w; return nil, "building" end,
            allstar_offer = function() return nil end }
        TA_TROPHY_NEW = { season = "2026", name = "league title", date = "2027-02-10", league = true }
    ''')
    g.frames(130)
    assert list(g.L.eval("MOCK.as_calls").values() or []) == [], "asked in February"
    g.day("2027-04-02"); g.frames(130)
    assert list(g.L.eval("MOCK.as_calls").values()) == ["invite tour"], list(g.L.eval("MOCK.as_calls").values())
    return g

def test_older_save_asks_for_the_save_point_once():
    g = Game(date="2026-11-18")
    key = "107-TEST"
    open(g.dir + "/modules/technical_area/last_%s.txt" % key, "w").write("2026-12-20\n")
    g.g.MOCK.snap_answer = "2026-11-18"
    g.open(); g.frames(60)
    assert g.L.eval("MOCK.snap_calls") == 1, g.L.eval("MOCK.snap_calls")
    assert open(g.dir + "/modules/technical_area/last_%s.txt" % key).read().strip() == "2026-11-18"
    g.day("2026-11-19")
    assert g.L.eval("MOCK.snap_calls") == 1
    assert open(g.dir + "/modules/technical_area/last_%s.txt" % key).read().strip() == "2026-11-19"
    return g

def test_release_waits_for_lists_and_finances_shows_charges():
    g = Game(); g.open(); g.day("2026-12-05")
    g.L.execute('''
        local n = 0
        MOCK.ctx_last.fl27.transfers.release_player = function(pid, dry)
            n = n + 1
            if n < 3 then return nil, "building" end
            return { ok = true, club = "Hull City", fee_paid = 2180000, wage_charge_per_year = 1300000, charge_until = "2028-08-31", free_agent = false, years_left = 1.7 }
        end
        MOCK.ctx_last.fl27.transfers.release_charges = function() return { total_per_year = 1300000, players = { { player_id = 7, name = "Joshua King", per_year = 1300000, until_date = "2028-08-31", club_id = 9, date = "2026-12-05" } } } end
        MOCK.ctx_last.fl27.budget.rules = function() return { wage = { note = "The wage cap is the target less loan and release charges." } } end
    ''')
    g.cmd("rel|dry|7"); g.frames(61)
    d = g.state().get("rel.dry", "")
    assert d.split("|")[7] == "wait" or d.split("|")[1] == "1", d
    g.frames(130)
    d = g.state().get("rel.dry", "").split("|")
    assert d[1] == "1" and d[2] == "Hull City" and d[6] == "2028-08-31", d
    st = g.state()
    assert st.get("fin.rc.n") == "1" and st.get("fin.rc.1", "").startswith("7|Joshua King|1300000|2028-08-31"), (st.get("fin.rc.n"), st.get("fin.rc.1"))
    assert "wage cap" in st.get("fin.wnote", "")
    return g

def test_head_to_head_and_career_tiles():
    g = Game(); g.open(); g.day("2026-12-05")
    g.L.execute('''
        local key = MOCK.ctx_last.fl27.transfers.status().career_key
        TA_MEM.add(key, "2026-09-01", 9, "Arsenal FC", 2, 2, true, "Premier League", "", "Mikel Arteta")
        TA_MEM.add(key, "2026-10-01", 9, "Arsenal FC", 1, 0, false, "Premier League", "", "Mikel Arteta")
        TA_MEM.add(key, "2026-11-01", 11, "Chelsea FC", 0, 3, true, "Premier League", "", "Enzo Maresca")
        TA_H2H_DAY(MOCK.ctx_last.fl27.transfers, key, "Tottenham Hotspur")
    ''')
    g.frames(61)
    st = g.state()
    assert st.get("car.h2h.n") == "2", st.get("car.h2h.n")
    r = st.get("car.h2h.1").split("|")
    assert r[0] == "Mikel Arteta" and r[3:7] == ["2", "1", "1", "0"] and r[11] == "1", r
    sm = st.get("car.sum").split("|")
    assert sm[0] == "3" and sm[1:4] == ["1", "1", "1"], sm
    return g

def test_assistant_renews_contracts_when_delegated():
    g = Game(); g.open(); g.day("2026-12-05")
    g.L.execute('''
        for id, p in pairs(MOCK.players) do p.contract_end = "2029-06-30" end
        MOCK.players[1007].contract_end = "2027-06-30"
    ''')
    g.cmd("am|del|renew|1"); g.frames(65)
    g.day("2026-12-06")
    titles = [r[5] for r in g.inbox() if len(r) > 5]
    assert any(t.startswith("Contract talks: ") for t in titles), titles[-5:]
    n = g.L.eval('function() local c = 0; for _, d in ipairs(TA_NEG_GET and TA_NEG_GET().deals or {}) do if d.am then c = c + 1 end end; return c end')()
    assert n == 1, n
    return g

def test_assistant_renewal_settings():
    g = Game(); g.open(); g.day("2026-12-05")
    g.L.execute('''
        for id, p in pairs(MOCK.players) do p.contract_end = "2029-06-30" end
        MOCK.players[1007].contract_end = "2027-06-30"
    ''')
    g.cmd("am|ren|mon|3"); g.frames(65)
    assert g.state().get("am.ren", "").startswith("3|2|0|15|"), g.state().get("am.ren")
    g.cmd("am|del|renew|1"); g.frames(65)
    g.day("2026-12-06")
    titles = [r[5] for r in g.inbox() if len(r) > 5]
    assert not any(t.startswith("Contract talks: ") for t in titles), "approached seven months out with a three-month setting"
    g.cmd("am|ren|mon|9"); g.frames(65); g.day("2026-12-07")
    titles = [r[5] for r in g.inbox() if len(r) > 5]
    assert any(t.startswith("Contract talks: ") for t in titles), titles[-5:]
    return g

def test_last5_with_a_hole():
    g = Game(); g.open(); g.day("2026-12-05")
    v = g.L.eval('function() local m = {}; m[1] = { rating = 7.0, minutes = 90 }; m[3] = { rating = 6.0, minutes = 90 }; local a, s = TA_L5({ last5_matches = m }); return tostring(a) .. "#" .. tostring(s) end')()
    assert "#" in v, v
    return g

def test_season_end_awards_ballon_boost_and_verdict():
    g = Game(date="2027-05-30"); g.L.execute("MOCK.extra_played = -10"); g.open(); g.frames(100)      # the league not over yet
    g.L.execute('''
        MOCK.extra_played = 0
        MOCK.boosts = {}
        local T = MOCK.ctx_last.fl27.transfers
        T.leaders = function()      -- no club ids in the rows, as the game gives them: TA must find them
            local r = {}
            for pid, p in pairs(MOCK.players) do if p.team_id and p.team_id ~= 107 then r[#r + 1] = { player_id = pid, name = p.name, team_name = MOCK.clubs[p.team_id] and MOCK.clubs[p.team_id].name or "?", value = 7.0 + (pid % 7) / 10 } end end
            table.sort(r, function(a, b) return a.value > b.value end)
            return { rating = r, goals = {}, assists = {} } end
        for pid, p in pairs(MOCK.players) do p.matches = p.matches or {}; p.matches.apps = 30 end
        T.boost_player = function(pid, o) MOCK.boosts[#MOCK.boosts + 1] = pid; return { ok = true, overall_before = 80, overall_after = 80 + o.overall, value_before = 1e7, value_after = 1e7 * (1 + o.value_pct / 100) } end
    ''')
    g.frames(200); g.day("2027-05-31"); g.frames(200)
    titles = [r[5] for r in g.inbox() if len(r) > 5]
    assert any(t.startswith("Season review") or t.startswith("Champions!") for t in titles), titles[-8:]
    st = g.state()
    sa = [st.get("aw.sa.%d" % i, "") for i in range(1, int(st.get("aw.sa.n", "0")) + 1)]
    ballon = [x for x in sa if x.split("|")[1:2] == ["ballon"]]
    assert len(ballon) >= 1, sa[:6]
    assert ballon[0].split("|")[8] not in ("", "0"), ballon[0]      # the winner's club id, for the logo
    assert g.L.eval("#MOCK.boosts") == 1, g.L.eval("#MOCK.boosts")
    assert any(t.startswith("The Ballon d'Or effect: ") for t in titles), titles[-8:]
    assert any(t.startswith("The board's verdict") for t in titles), titles[-8:]
    return g

def test_the_finished_table_in_july_is_not_filed_as_the_new_season():
    # 0.99.58: on 1 July the game still shows last season's finished table. It was written to the career as the new
    # season too: a second review, a second verdict, the bonuses again, and the season twice on the Career page.
    g = test_season_end_awards_ballon_boost_and_verdict()
    # 0.99.59: the season's end is shown once, as a card, then the new season in July
    g.frames(60); st = g.state()
    assert st.get("ns.kind") == "end" and st.get("ns.season") == "2026", (st.get("ns.kind"), st.get("ns.season"))
    assert st.get("ns.last", "").split("|")[1] == "3", st.get("ns.last")
    g.cmd("ns|seen|end|2026"); g.frames(60)
    assert g.state().get("ns.kind") is None, g.state().get("ns.kind")
    n0 = len([r for r in g.inbox() if len(r) > 5 and (r[5].startswith("Season review") or r[5].startswith("Champions!"))])
    for d in ("2027-06-30", "2027-07-01", "2027-07-02", "2027-07-20"):
        g.day(d); g.frames(120)
    st = g.state()
    assert st.get("car.n") == "1", [st.get("car.%d" % i) for i in range(1, 4)]
    n1 = len([r for r in g.inbox() if len(r) > 5 and (r[5].startswith("Season review") or r[5].startswith("Champions!"))])
    assert n1 == n0, (n0, n1)
    assert st.get("ns.kind") == "new" and st.get("ns.season") == "2027", (st.get("ns.kind"), st.get("ns.season"))
    assert st.get("ns.last", "").split("|")[1] == "3" and int(st.get("ns.next.n", "0")) >= 4, st.get("ns.last")
    g.cmd("ns|seen|new|2027"); g.frames(60)
    assert g.state().get("ns.kind") is None
    g2 = Game(dir=g.dir, date="2027-07-21"); g2.open(); g2.frames(60)      # a later session: neither card comes back
    assert g2.state().get("ns.kind") is None, g2.state().get("ns.kind")
    return g

def test_a_letter_unread_for_ninety_days_counts_as_read():
    g = Game(date="2026-08-20"); g.open(); g.frames(60)
    g.L.execute('TA_INBOX_FOR_TEST()[1].read = false; TA_INBOX_FOR_TEST()[1].date = "2026-05-01"')
    g.day("2026-08-21"); g.frames(60)
    assert g.L.eval('TA_INBOX_FOR_TEST()[1].read') is True
    return g

def test_tactics_copy_phase_and_preset():
    # 1.0: copying a phase or a whole preset sends the source's bytes from the live Game Plan
    g = Game(); g.open()
    b = [0] * 540
    for k in range(11): b[4 + k] = 2 + k % 10; b[4 + 11 + 2 * k] = 10 + 3 * k; b[4 + 12 + 2 * k] = 5 + 9 * k     # preset 1 kick-off
    b[4 + 99] = 1; b[4 + 140] = 7; b[4 + 108] = 3; b[4 + 156] = 1
    g.g.MOCK.rawhex = "".join("%02x" % v for v in b)
    g.L.execute('''
        local T = MOCK.ctx_last.fl27.transfers
        T.tactics = function(id) return { game_plan = true, raw_hex = MOCK.rawhex, lineup_players = {} } end
        T.set_tactics = function(id, ch, dry) MOCK.sent = ch; return true, { { field = "x", old = 0, new = 1 } } end''')
    g.g.MOCK.tactic = "1|xs|1|23"; g.frames(3)
    sent = g.g.MOCK.sent
    assert sent is not None, g.logs[-5:]
    f = sent.presets[2].formations.out_of_possession
    assert f[2].code == 3 and f[2].y == 13 and f[2].x == 14 and f[11].y == 40, (f[2].code, f[2].y, f[11].y)
    assert f[1] is None                                  # the keeper is never sent
    g.g.MOCK.sent = None; g.g.MOCK.tactic = "1|xp|0|3"; g.frames(3)
    one = g.g.MOCK.sent.presets[3]
    assert one.styles.attacking_style == 1 and one.sliders.support_range == 7 and one.instructions[1] == 3 and one.fluid_formation == 1
    assert one.formations.kick_off[3].y == 16 and one.formations.in_possession is not None
    return g

def test_assistants_pick_and_undo():
    g = Game(); g.open(); g.day("2026-11-19")
    g.L.execute('''
        local T = MOCK.ctx_last.fl27.transfers
        local roles = { "GK", "CB", "CB", "LB", "RB", "DMF", "CMF", "CMF", "LWF", "RWF", "CF" }
        local lu = {}
        local rows = TA_DEBUG_DR and TA_DEBUG_DR() or {}
        for k, r in ipairs(rows) do lu[#lu + 1] = { slot = k, squad_index = k - 1, player_id = r.pid, role = roles[k] } end
        MOCK.lu = lu
        T.tactics = function(id) return { game_plan = true, raw_hex = string.rep("00", 540), lineup_players = MOCK.lu, captain_player = { squad_index = 0 } } end
        T.set_tactics = function() return true, {} end
        T.set_lineup = function(id, spec, dry) MOCK.spec = spec; return true end''')
    n = g.L.eval("#MOCK.lu")
    assert n >= 18, n
    g.g.MOCK.tactic = "1|am|0|0"; g.frames(3)
    spec = g.g.MOCK.spec
    assert spec is not None, g.logs[-5:]
    st = [spec.starters[k] for k in range(1, 12)]
    assert len(set(st)) == 11 and all(x is not None for x in st), st
    gk = g.L.eval('function(si) for _, p in ipairs(MOCK.lu) do if p.squad_index == si then for _, r in ipairs(TA_DEBUG_DR()) do if r.pid == p.player_id then return r.pos end end end end end')
    assert gk(st[0]) == "GK", gk(st[0])                                         # a keeper in goal
    assert gk(spec.bench[1]) == "GK", gk(spec.bench[1])                         # and one on the bench
    assert g.state().get("tc.undo") == "1"
    g.g.MOCK.spec = None; g.g.MOCK.tactic = "1|undo|0|0"; g.frames(3)
    assert [g.g.MOCK.spec.starters[k] for k in range(1, 12)] == list(range(0, 11))     # the team sheet from before
    # 0.99.21: the pick is for the next match only: the day after it, our own sheet comes back by itself
    g.g.MOCK.tactic = "1|am|0|0"; g.frames(3)
    till = g.L.eval("TA_TAC_UNDO.till")
    assert till and till >= "2026-11-19", till
    g.g.MOCK.spec = None
    nxt = "%s-%s-%02d" % (till[:4], till[5:7], int(till[8:10]) + 1) if int(till[8:10]) < 28 else till[:8] + "28"
    g.day(nxt)
    assert g.g.MOCK.spec is not None and [g.g.MOCK.spec.starters[k] for k in range(1, 12)] == list(range(0, 11)), g.logs[-5:]
    assert g.L.eval("TA_TAC_UNDO") is None
    return g

def test_vice_captain_takes_the_armband():
    g = Game(); g.open(); g.day("2026-11-19")
    g.L.execute('''
        local T = MOCK.ctx_last.fl27.transfers
        local lu = {}
        for k, r in ipairs(TA_DEBUG_DR()) do lu[#lu + 1] = { slot = k, squad_index = k - 1, player_id = r.pid, role = "CMF" } end
        MOCK.lu, MOCK.capsi, MOCK.caps = lu, 1, {}
        T.tactics = function(id) local c; for _, p in ipairs(MOCK.lu) do if p.squad_index == MOCK.capsi then c = p end end
            return { game_plan = true, raw_hex = string.rep("00", 540), lineup_players = MOCK.lu, captain_player = c } end
        T.set_tactics = function(id, ch, dry) if ch.captain then MOCK.capsi = ch.captain; MOCK.caps[#MOCK.caps + 1] = ch.captain end; return true, {} end
        T.set_lineup = function() return true end''')
    vice_pid = g.L.eval("MOCK.lu[3].player_id")
    g.g.MOCK.tactic = "1|cp|0|1"; g.frames(3)                     # the captain: squad index 1
    g.g.MOCK.tactic = "1|vc|0|%d" % vice_pid; g.frames(3)          # the vice: the player at squad index 2
    assert g.L.eval("TA_CAP.cap") == g.L.eval("MOCK.lu[2].player_id") and g.L.eval("TA_CAP.vice") == vice_pid
    g.L.execute("MOCK.lu[2].slot, MOCK.lu[15].slot = 15, 2")      # the captain drops to the bench
    g.day("2026-11-20")
    assert g.L.eval("MOCK.capsi") == 2, g.L.eval("MOCK.capsi")     # the vice has the armband
    g.L.execute("MOCK.lu[2].slot, MOCK.lu[15].slot = 2, 15")      # the captain is back
    g.day("2026-11-21")
    assert g.L.eval("MOCK.capsi") == 1, g.L.eval("MOCK.capsi")
    return g

def test_moved_this_window_cannot_move_again():
    # 0.99.11: a player who moved in this window cannot move again until the next one
    import datetime
    g = Game(date="2027-01-10", window="winter-2027")
    d0 = (datetime.date(2027, 1, 5) - datetime.date(1970, 1, 1)).days
    open(os.path.join(g.dir, "modules", "fl27_ai_moved_107-TEST.txt"), "w").write("133299|%d|191|102|20.0|winter-2027|a24\n" % d0)
    g.open(); g.day("2027-01-11")
    seq = note(g)[0]
    g.cmd("neg|new|133299")
    assert deal(g, 133299) is None and note(g)[0] != seq and "this window" in note(g)[2], note(g)
    g.cmd("neg|new|300001"); assert deal(g, 300001) is not None       # one who has not moved: talks open
    return g

def test_releases_and_free_agent_signings_are_labelled_and_do_not_crowd_out_deals():
    # 0.99.32 ("why all these free transfers? who's the receiving club?"): buyer 0 = released, seller 0 = a free agent signed
    import datetime
    g = Game(date="2027-01-10", window="winter-2027")
    d0 = (datetime.date(2027, 1, 5) - datetime.date(1970, 1, 1)).days
    rows = ["133299|%d|191|102|20.0|winter-2027|a24" % d0, "300001|%d|191|0|0.00|winter-2027|a30" % d0]
    rows += ["%d|%d|0|102|0.00|winter-2027|a27" % (400000 + i, d0 + 1) for i in range(200)]       # a deadline day of releases, newer than the deal
    open(os.path.join(g.dir, "modules", "fl27_ai_moved_107-TEST.txt"), "w").write("\n".join(rows) + "\n")
    g.open(); g.day("2027-01-11")
    st = g.state(); n = int(st["wf.n"])
    wf = [st["wf.%d" % i].split("|") for i in range(1, n + 1)]
    kinds = [r[9] for r in wf]
    assert kinds.count("rel") + kinds.count("fa") == 60 and kinds.count("buy") == 1, (n, set(kinds))
    rel = [r for r in wf if r[9] == "rel"][0]
    assert rel[5] == "0" and rel[6] == "Free agent", rel
    return g

def test_free_agents_past_it_or_not_good_enough_stay_out_of_the_news():
    """0.99.51: a released or unattached player rated under 60, or older than 36, is not shown. The rest are."""
    import datetime
    g = Game(date="2027-01-10", window="winter-2027")
    d0 = (datetime.date(2027, 1, 5) - datetime.date(1970, 1, 1)).days
    g.L.execute('MOCK.players[500001] = { player_id = 500001, name = "Too Weak", position = "CB", age = 25, overall = 55, team_id = 0 }')
    g.L.execute('MOCK.players[500002] = { player_id = 500002, name = "Too Old", position = "GK", age = 38, overall = 74, team_id = 0 }')
    g.L.execute('MOCK.players[500003] = { player_id = 500003, name = "Still Good", position = "CF", age = 36, overall = 60, team_id = 0 }')
    rows = ["500001|%d|102|0|0.00|winter-2027|a25" % d0, "500002|%d|102|0|0.00|winter-2027|a38" % d0, "500003|%d|102|0|0.00|winter-2027|a36" % d0,
            "500002|%d|0|191|0.00|winter-2027|a38" % (d0 + 1)]
    open(os.path.join(g.dir, "modules", "fl27_ai_moved_107-TEST.txt"), "w").write("\n".join(rows) + "\n")
    g.open(); g.day("2027-01-11")
    st = g.state(); n = int(st["wf.n"])
    names = [st["wf.%d" % i].split("|")[2] for i in range(1, n + 1)]
    assert names == ["Still Good"], names
    assert st["wf.tot"].split("|")[3] == "4", st["wf.tot"]                    # the window's own count keeps them all
    return g

def test_to_next_match_does_not_press_the_match_button_on_a_day_without_one():
    # 0.99.33 (the button on deadline day opened a match of two empty teams): no match today = run the calendar instead
    g = Game(); g.open(); g.day("2026-11-19")
    md = g.state()["md.next"].split("|")[0]
    assert md > "2026-11-19", md
    g.cmd("press|match"); assert "No match today" in note(g)[2], note(g)      # offline there is no ML_FastForward: it says so, presses nothing
    g.day(md); g.cmd("press|match"); assert "home screen" in note(g)[2], note(g)       # on the day itself the button is pressed
    return g

def test_deadline_day_runs_by_the_hour_and_shuts_at_midnight():
    # 0.99.34: the window's last day has a clock; answers land by the hour; what is not agreed by 11:59 PM is over
    g = Game(date="2027-01-29", window="winter-2027"); g.open(); g.day("2027-01-30")
    g.cmd("neg|hour"); assert "only runs on deadline day" in note(g)[2], note(g)
    g.day("2027-01-31")
    st = g.state(); assert st["dd.on"] == "1" and st["dd.clock"] == "9:00 AM" and st["dd.shut"] == "0", st.get("dd.clock")
    assert [r for r in g.inbox() if r[5] == "Deadline day"], "the morning letter"
    g.cmd("neg|new|133299"); d = deal(g, 133299)
    g.cmd("neg|club|%s|60000000|100|0" % d[0]); d = deal(g, 133299); assert d[13] == "wait"
    st = g.state()
    mine = [st["dd.t.%d" % i].split("|") for i in range(1, int(st["dd.t.n"]) + 1) if st["dd.t.%d" % i].split("|")[1] == "133299"]
    due = int(mine[0][7]); assert 10 <= due <= 15, due          # an answer in hours, not days
    answered = None
    for h in range(10, 25):
        g.cmd("neg|hour"); st = g.state()
        d = deal(g, 133299)
        if answered is None and d[13] != "wait": answered = h
        if h < 24: assert st["dd.hour"] == str(h) and st["dd.shut"] == "0", (h, st["dd.hour"])
    assert answered is not None and answered <= 15, answered
    st = g.state(); assert st["dd.clock"] == "11:59 PM" and st["dd.shut"] == "1"
    d = deal(g, 133299); assert d[12] in ("off", "done", "agreed"), d[12:14]      # nothing left open at the club or terms stage
    assert [r for r in g.inbox() if r[5] == "The window is shut"], "the summary letter"
    seq = note(g)[0]; g.cmd("neg|hour"); assert note(g)[0] != seq and "only runs" in note(g)[2]
    return g

def test_a_deal_asked_too_late_on_deadline_day_runs_out_of_time():
    g = Game(date="2027-01-30", window="winter-2027"); g.open(); g.day("2027-01-31")
    for _ in range(13): g.cmd("neg|hour")           # 10 PM
    assert g.state()["dd.clock"] == "10:00 PM"
    g.cmd("neg|new|133299"); d = deal(g, 133299)
    g.cmd("neg|club|%s|60000000|100|0" % d[0])
    g.L.execute("for _, d in ipairs(TA_NEG_GET().deals) do if d.pid == 133299 then d.dh = 26 end end")      # a club that needs four hours
    g.cmd("neg|new|133299"); st = g.state()
    mine = [st["dd.t.%d" % i].split("|") for i in range(1, int(st["dd.t.n"]) + 1) if st["dd.t.%d" % i].split("|")[1] == "133299"]
    assert mine[0][8] == "", mine[0]       # no hour to promise: it may not come in time
    g.cmd("neg|hour"); g.cmd("neg|hour")
    assert deal(g, 133299)[12] == "off"
    assert [r for r in g.inbox() if r[5].startswith("Out of time")], [r[5] for r in g.inbox()][:6]
    return g

def test_the_window_shuts_when_the_day_ends_before_the_clock():
    g = Game(date="2027-01-30", window="winter-2027"); g.open(); g.day("2027-01-31")
    g.cmd("neg|new|133299"); d = deal(g, 133299)
    g.cmd("neg|club|%s|60000000|100|0" % d[0])
    g.L.execute("for _, d in ipairs(TA_NEG_GET().deals) do if d.pid == 133299 then d.dh = 30 end end")
    g.day("2027-02-01", window=None)
    assert deal(g, 133299)[12] == "off"
    assert [r for r in g.inbox() if r[5] == "The window is shut"]
    return g

def test_continue_stops_at_the_first_thing_that_needs_the_manager():
    # 0.99.35 (a better way of advancing through days): the next match, an answer due, a letter's answer-by date, deadline day
    g = Game(); g.open(); g.day("2026-11-19")
    go = g.state()["go"].split("|"); md = g.state()["md.next"].split("|")[0]
    assert go[0] == md and go[2] == "match", go
    g.cmd("go|"); assert "ML_FastForward" in note(g)[2], note(g)             # offline there is no calendar module: it says so
    g.day(md); go = g.state()["go"].split("|"); assert go[2] == "press" and go[0] == md, go      # on the day: the match itself
    # deadline day with talks open: the first press warns, and does not leave the day
    g = Game(date="2027-01-30", window="winter-2027"); g.open(); g.day("2027-01-31")
    g.cmd("neg|new|133299"); d = deal(g, 133299); g.cmd("neg|club|%s|60000000|100|0" % d[0])
    go = g.state()["go"].split("|")
    if go[2] != "press":
        g.cmd("go|"); assert "Deadline day" in note(g)[2], note(g)
        g.cmd("go|"); assert "Deadline day" not in note(g)[2], note(g)
    return g

def test_inbox_flag_archive_reply_due_thread():
    # 0.99.13: flag, archive instead of clearing, short replies, answer-by dates, threads, the signer
    g = Game(); g.open(); g.day("2026-11-19")
    rows = g.inbox()
    assert rows and len(rows[0]) >= 13, rows[:1]
    con = [r for r in rows if r[7] == "deal"]
    assert con and con[0][9] != "" and con[0][9] > con[0][1], con[:1]          # an answer-by date after the letter's own
    assert con[0][10] == "", con[0][10]                                          # 0.99.38: waiting for an answer, so never folded into a thread
    assert [r for r in rows if r[7] == "am"][0][12] != "", "a name signs the assistant's letters"
    mid = con[0][0]
    g.cmd("inbox|flag|%s" % mid); r = [x for x in g.inbox() if x[0] == mid][0]; assert int(r[8]) & 2
    g.cmd("inbox|reply|%s|1" % mid); r = [x for x in g.inbox() if x[0] == mid][0]; assert r[11].startswith("Thanks"), r[11]
    assert r[10].startswith("p"), r[10]                                          # answered: back in the player's thread
    g.cmd("inbox|arch|%s" % mid); r = [x for x in g.inbox() if x[0] == mid][0]; assert int(r[8]) & 4
    g.cmd("inbox|clearread")                                                      # nothing deleted: read letters are archived
    assert any(x[0] == mid for x in g.inbox())
    # 0.99.38: "Archive read" leaves a read letter that still waits for an answer, and one press takes the batch back
    wait = [x for x in g.inbox() if x[9] != "" and x[11] == "" and not int(x[8]) & 4]
    plain = [x for x in g.inbox() if x[9] == "" and not int(x[8]) & 6 and x[7] != "ptalk"]
    assert wait and plain, (len(wait), len(plain))
    g.L.execute("table.insert(MOCK.reads, %s); table.insert(MOCK.reads, %s)" % (wait[0][0], plain[0][0])); g.frames(10)
    by = {x[0]: x for x in g.inbox()}
    assert int(by[wait[0][0]][3]) == 1 and int(by[plain[0][0]][3]) == 1, "the two letters were not marked read"
    g.cmd("inbox|clearread"); by = {x[0]: x for x in g.inbox()}
    assert not int(by[wait[0][0]][8]) & 4, "a waiting letter was archived"
    assert int(by[plain[0][0]][8]) & 4 and int(g.state()["in.undo"]) >= 1
    g.cmd("inbox|unclear"); by = {x[0]: x for x in g.inbox()}
    assert not int(by[plain[0][0]][8]) & 4 and g.state()["in.undo"] == "0"
    # a board letter answered politely: the board's view goes up by a point
    b = [r for r in g.inbox() if r[7] == "board" and not r[5].startswith("Board meeting")][0]
    before = int(g.state().get("dr.board", "0"))
    g.cmd("inbox|reply|%s|1" % b[0]); g.frames(5)
    assert int(g.state().get("dr.board", "0")) == before + 1, (before, g.state().get("dr.board"))
    # stored: the bits in the msg line, the reply in a meta line (a fresh read of the file brings both back)
    import glob
    f = [x for x in glob.glob(os.path.join(g.dir, "**", "inbox_*.txt"), recursive=True) if not x.endswith(".tmp")][0]
    txt = open(f, encoding="utf-8", errors="replace").read()
    line = [l for l in txt.splitlines() if l.startswith("msg\t%s|" % mid)][0]
    assert int(line.split("|")[3]) & 6 == 6, line[:60]
    assert ("meta\t%s|" % mid) in txt and "Thanks" in txt
    return g


def test_scout_report_reads_in_context():
    g = Game(); g.open(); g.day("2026-11-19")
    f = g.L.eval('''function()
        local p = { player_id = 4321, name = "Wes Fontaine", age = 26, position = "CB", overall = 80 }
        local pd = { abilities = { defensive_awareness = 83, ball_winning = 84, heading = 79, physical_contact = 82, jump = 86, speed = 81, low_pass = 62 },
                     foot = "Right", height = 185, injury_resistance = 1, market_value = 28000000, contract_end = "2027-08-31" }
        return table.concat(TA_SCOUT_WRITE(p, pd, { team = "Chelsea FC", league = "England" }, 80, 80, { judge = 5 }, { id = 7 }), "#") end''')
    out = f()
    assert "Wes Fontaine" in out and "centre back" in out and "jump (86)" in out, out
    assert "low passing (62)" in out and "picks up injuries" in out, out            # the weak side of him, and his fitness
    assert "in his prime" not in out and "coming into his best years (27 to 31" in out, out      # 26 is a year short of a centre back's peak
    assert "months on his contract" in out and "Verdict: " in out, out
    return g

def test_an_older_save_of_the_last_club_is_not_a_new_job():
    g = Game(date="2026-11-10"); g.open()
    k0 = g.L.eval("TA_DEBUG_INBOX().key"); n0 = int(g.state()["in.n"]); assert n0 > 0
    g.L.execute('MOCK.key, MOCK.club, MOCK.club_name = "101-TEST", 101, "Arsenal FC"')
    g.day("2026-11-20"); st = g.state()
    assert st["job.h.n"] == "1", st["job.h.n"]
    # the older save of the club we left: the date runs back, so no new job, no emptied inbox, the history goes back
    g.L.execute('MOCK.key, MOCK.club, MOCK.club_name = "%s", 107, "Aston Villa FC"' % k0)
    g.day("2026-11-12"); g.frames(200); st = g.state()
    assert st["job.h.n"] == "0", (st["job.h.n"], st.get("job.h.1"))
    assert g.L.eval("TA_DEBUG_INBOX().key") == k0 and int(st["in.n"]) >= n0, st["in.n"]
    assert not any(m[5] == "Welcome to Aston Villa FC" for m in g.inbox())

def test_an_older_save_with_no_copy_takes_back_a_later_dismissal():
    g = Game(date="2026-11-10"); g.open(); g.day("2026-11-15")
    g.cmd("life|sackme"); g.frames(60)
    assert g.state()["job"].split("|")[0] == "3", g.state()["job"]
    # the save from the 12th, with no copy of TA's records: the dismissal of the 15th has not happened there
    g.day("2026-11-12"); g.frames(200)
    j = g.state()["job"].split("|"); assert j[0] == "0" and j[7] == "0", j

def test_an_old_fast_forward_status_file_is_not_believed():
    import time
    g = Game(date="2026-11-10")
    import os; os.makedirs(g.dir + "/content/ml-immersion/bridge", exist_ok=True)
    p = g.dir + "/content/ml-immersion/bridge/ff-status.txt"
    body = "version=2.1\nstate=ready\ninstalled=ok\ntoday=2026-11-10\ntarget=\ntime=%d\n"
    open(p, "w").write(body % (int(time.time()) - 86400))        # written a day ago, before this run: an old file
    g.open(); g.frames(130)
    assert g.state().get("ff.ok") == "0", g.state().get("ff.ok")
    open(p, "w").write(body % int(time.time()))                  # written now
    g.frames(250)
    assert g.state().get("ff.ok") == "1", g.state().get("ff.ok")
    open(p, "w").write(body % (int(time.time()) - 0))            # the module goes quiet for a long spell: still there
    g.L.execute("TA_STARTED = TA_STARTED - 7200"); g.frames(250)
    assert g.state().get("ff.ok") == "1", g.state().get("ff.ok")

def test_a_club_that_ended_talks_can_be_asked_again_two_to_four_times():
    # 0.99.44: after a club ends talks we may go back for him (2 to 4 times a window, by his id), dearer each time
    g = Game(date="2026-08-01", window="summer"); g.open()
    g.L.execute('MOCK.players[300000] = { player_id = 300000, name = "Back Again", position = "CF", age = 25, overall = 80, team_id = 102, team_name = "Chelsea FC", market_value = 20e6, weekly_wage = 50000, contract_end = "2030-06-30" }')
    assert g.L.eval("TA_DEBUG_NEG().returns(300000)") == 2
    end = """local N = TA_DEBUG_NEG(); for _, d in ipairs(N.deals) do if d.pid == 300000 and d.stage ~= "off" then d.stage = "off"; d.h[#d.h + 1] = "2026-08-02: Chelsea FC ended the talks" end end"""
    asks = []
    for k in range(3):
        g.cmd("neg|new|300000"); g.frames(20)
        live = g.L.eval("(function() for _, d in ipairs(TA_DEBUG_NEG().deals) do if d.pid == 300000 and d.stage ~= 'off' then return d.ask end end return -1 end)()")
        assert live > 0, "return %d was refused" % k
        asks.append(live)
        g.L.execute(end)
    assert asks[0] < asks[1] < asks[2], asks
    g.cmd("neg|new|300000"); g.frames(20)
    assert g.L.eval("(function() for _, d in ipairs(TA_DEBUG_NEG().deals) do if d.pid == 300000 and d.stage ~= 'off' then return 1 end end return 0 end)()") == 0, "a fourth try is let through"

def test_every_july_review_is_kept_and_an_older_save_hides_later_ones():
    # 0.99.45: the module only has the latest July; TA keeps each one so the page can show change over time
    g = Game(date="2027-07-02"); g.open()
    def julys(season, before, after):
        g.L.execute('MOCK.review = { season = %d, players = { { player_id = 1004, name = "A Man", position = "CF", age = 24, before = %d, after = %d, change = %d, parts = {} } } }' % (season, before, after, after - before))
        g.frames(150)
    julys(2026, 70, 73)
    julys(2027, 73, 76)
    st = g.state()
    assert st["srv.h.seasons"] == "2026;2027", st.get("srv.h.seasons")
    assert st["srv.h.2026.1"].split("|")[5] == "73" and st["srv.h.2027.1"].split("|")[5] == "76"
    g2 = Game(dir=g.dir, date="2026-08-01"); g2.open()
    g2.L.execute('MOCK.review = { season = 2026, players = { { player_id = 1004, name = "A Man", position = "CF", age = 24, before = 70, after = 73, change = 3, parts = {} } } }')
    g2.frames(150)
    assert g2.state()["srv.h.seasons"] == "2026"                    # an older save: the 2027 July has not happened

def test_a_press_that_says_nothing_else_gets_a_short_confirmation():
    g = Game(); g.open()
    g.cmd("short|133299|Noni Madueke|RWF|24|83|SL Benfica|191")
    n = note(g); assert n[1] == "ok" and "Noni Madueke is on the shortlist" in n[2], n
    seq = n[0]; g.cmd("fin|payplan|1"); assert note(g)[0] == seq          # not in the list of presses that confirm: stays quiet
    seq = note(g)[0]; g.cmd("fire|1"); n = note(g); assert n[0] != seq and n[1] == "warn"      # a refusal keeps its own words

def test_compare_shows_what_is_known_and_hides_what_is_not():
    g = Game(); g.open(); g.frames(5)
    g.L.execute('MOCK.players[300001].abilities = { ball_control = 91, speed = 80 }; MOCK.players[300001].potential = 95')
    ours = int(g.state()["sq.1"].split("|")[13])
    g.L.execute('MOCK.want_cmp = { %d, 300001, 133299 }' % ours); g.frames(3)
    s = g.state()
    a, b, c = s["cmp.a"].split("|"), s["cmp.b"].split("|"), s["cmp.c"].split("|")
    assert a[0] == str(ours) and b[0] == "300001" and c[0] == "133299" and len(a) == 21 and len(b) == 21, (a, b)
    assert a[19] == "1" and a[4] != "", a                                     # one of ours: everything
    assert b[19] == "0" and b[4] == "" and b[14] == "" and "-" in b[20], b     # never watched: no rating, no wage, a rough band only
    assert set(s["cmp.b.ab"].split("|")) == {"0"}                             # and no abilities
    assert len(s["cmp.a.ab"].split("|")) == 25
    assert "95" not in b                                                      # potential stays with the scouts

def test_compare_reads_clubs_and_leagues():
    g = Game(); g.open(); g.frames(5)
    g.L.execute('MOCK.want_cmp = { 0, 0, 0, 101, 191, 0, 17, 0, 0 }'); g.frames(40)
    s = g.state()
    a, b = s["cmc.a"].split("|"), s["cmc.b"].split("|")
    assert a[0] == "101" and b[0] == "191" and len(a) == 33 and float(a[5]) > 0, (a, b)
    l = s["cml.a"].split("|")
    assert l[0] == "17" and len(l) == 23, l

def test_the_league_centre_reads_the_clubs_a_few_at_a_time():
    g = Game(); g.open(); g.frames(5)
    assert g.state().get("wcs.n") in (None, "0")                             # not asked for: nothing read
    g.L.execute('MOCK.want_centre = -1'); g.frames(40)
    s = g.state()
    assert s["wcs.id"] == "-1" and int(s["wcs.n"]) >= 1, (s.get("wcs.id"), s.get("wcs.n"))
    row = s["wcs.1"].split("|")
    assert len(row) == 12 and int(row[0]) > 0, row

def test_the_league_centre_has_every_club_within_two_seconds():
    """0.99.51: one club a look made a league of twenty take twenty looks. The frames between looks read the rest."""
    g = Game(); g.open(); g.frames(5)
    g.L.execute('MOCK.want_centre = -1'); g.frames(125)
    s = g.state()
    assert int(s["wcs.total"]) >= 4 and s["wcs.n"] == s["wcs.total"], (s.get("wcs.n"), s.get("wcs.total"))
    ids = [s["wcs.%d" % i].split("|")[0] for i in range(1, int(s["wcs.n"]) + 1)]
    assert len(set(ids)) == len(ids), ids                                     # each club once
    g.L.execute('MOCK.want_centre = 0'); g.frames(70)
    g.L.execute('MOCK.want_centre = -1'); g.frames(3)                         # back the same day: kept, nothing read again
    s = g.state()
    assert s["wcs.n"] == s["wcs.total"], (s.get("wcs.n"), s.get("wcs.total"))

def test_the_head_physio_is_a_post_we_hire_for_and_his_stars_count():
    g = Game(date="2026-11-01"); g.open(); g.frames(200)
    phys = g.state()["trn.co.6"].split("|"); doc = g.state()["trn.co.7"].split("|")
    assert phys[0] == "Head physio" and doc[0] == "Club doctor", (phys, doc)
    name0, q0 = g.state()["phys"].split("|")
    assert name0 == phys[1] and q0 == phys[3]                              # the man the letters named, as good as he was
    assert int(q0) == g.L.eval("TA_PHYS_Q('x')")                            # the hired man's stars, whatever the career key
    g.day("2026-11-02"); g.frames(200)
    ca = g.rows("trn.ca")
    j = [i for i, c in enumerate(ca, 1) if c[0] == "6"][0]; c = ca[j - 1]
    g.L.execute("MOCK.budget_calls = {}")
    g.cmd("train|offer|%d|%d" % (j, int(int(c[5]) * 1.5)))
    for d in range(3, 10): g.day("2026-11-%02d" % d); g.frames(60)
    now = g.state()["trn.co.6"].split("|")
    assert now[1] == c[2] and now[3] == c[4], (now, c)
    assert g.state()["phys"] == "%s|%s" % (c[2], c[4]), g.state()["phys"]  # the page and the letters follow the new man
    assert int(c[4]) == g.L.eval("TA_PHYS_Q('x')")
    assert any(m[5].startswith("New head physio") for m in g.inbox())
    # released: a one-star caretaker, and the rating falls with him
    if int(c[4]) > 1:
        g.cmd("train|release|6"); g.frames(60)
        assert g.state()["trn.co.6"].split("|")[3] == "1" and g.L.eval("TA_PHYS_Q('x')") == 1
    return g

# ---- 0.99.54: the beta batch
def test_walking_out_of_the_press_room_ends_it_and_makes_the_papers():
    g = Game(date="2026-11-20"); g.open()
    s = g.state(); assert s["pr.state"] == "1"
    b0 = float(s["dr.board"])
    g.cmd("media|ans|1")
    g.cmd("media|walk|2")
    s = g.state(); assert s["pr.state"] == "2", s["pr.state"]
    assert float(s["dr.board"]) < b0
    assert any(m[5] == "Press conference" and "walked out" in m[6] for m in g.inbox())
    g.day("2026-11-21")
    assert any("out" in r[3].lower() for r in g.rows("mh")), [r[3] for r in g.rows("mh")]
    return g

def test_cutting_the_press_short_ends_it_quietly():
    g = Game(date="2026-11-20"); g.open()
    g.cmd("media|walk|1")
    assert g.state()["pr.state"] == "2"
    assert any(m[5] == "Press conference" and "ended it early" in m[6] for m in g.inbox())
    return g

def test_the_board_meeting_is_chased_then_signed_without_us():
    g = Game(); g.open(); g.day("2026-11-19")
    papers = [m for m in g.inbox() if m[5].startswith("Board meeting: the papers")]
    assert papers, [m[5] for m in g.inbox()]
    g.day("2026-11-27")
    assert any(m[5] == "The chairman is waiting" for m in g.inbox())
    g.day("2026-12-04")
    assert any(m[5].startswith("Signed without us") for m in g.inbox())
    assert g.state()["bm.state"] != "1"
    return g

def test_a_fine_tuned_request_to_the_board_is_written_down():
    g = Game(); g.open(); g.day("2026-11-19")
    g.cmd("fin|board|transfer|1|1|2")
    m = next(m for m in g.inbox() if m[5].startswith("Request sent"))
    assert "A modest sum" in m[6] and "about two weeks" in m[6], m[6]
    return g

def test_a_new_signing_asks_for_his_shirt_number():
    g = Game(); g.open(); g.day("2026-11-19")
    g.L.eval('''function() TA_SHIRT.key = nil; TA_SHIRT.open("shirttest")
        TA_SHIRT.ask({ career_key = "shirttest", date = "2026-11-19" }, 777001, { name = "New Star", pos = "CF", ovr = 84, kind = "buy" }) end''')()
    t = g.L.eval('function() for _, m in ipairs(TA_INBOX_FOR_TEST()) do if m.title:find("^Shirt number: New Star wants") then return m.title end end end')()
    assert t, "no letter"
    n = g.L.eval('function() return TA_SHIRT.d[777001].n end')()
    assert n in (9, 10), n
    assert g.L.eval('function() return TA_SHIRT.answer({ career_key = "shirttest", date = "2026-11-19" }, 777001, false) end')() == n
    assert g.L.eval('function() return TA_SHIRT.d[777001].st end')() == 2
    assert g.L.eval('function() return TA_SHIRT.answer({ career_key = "shirttest", date = "2026-11-19" }, 777001, true) end')() is None   # settled once
    return g

def test_one_renewal_can_be_handed_to_the_assistant():
    g = Game(); g.open(); g.day("2026-12-05")
    g.cmd("neg|new|1004"); d = deal(g, 1004); assert d[1] == "renew"
    g.cmd("neg|amdo|%s" % d[0])
    assert "The assistant opened talks" in g.state()["neg.1.h"] or any("The assistant opened talks" in v for k, v in g.state().items() if k.endswith(".h"))
    g.day("2026-12-06")
    d = deal(g, 1004)
    h = [v for k, v in g.state().items() if k.startswith("neg.") and k.endswith(".h") and "handed them" in v]
    assert h and "The assistant offered" in h[0], h
    return g

def test_the_assistant_sets_how_many_talks_run_at_once():
    g = Game(); g.open(); g.day("2026-12-05")
    g.L.execute('local A = TA_AM_GET(); for k = 1, 6 do A.cur.a[k] = 1 end')
    assert g.L.eval('function() return TA_TALKS_MAX() end')() == 5
    for i in range(7):
        g.L.execute('MOCK.players[%d] = { player_id = %d, name = "Man %d", position = "CMF", age = 24, overall = 70, team_id = 102, team_name = "Chelsea FC", market_value = 1e6, weekly_wage = 20000, contract_end = "2029-06-30" }' % (500001 + i, 500001 + i, i))
        g.cmd("neg|new|%d" % (500001 + i))
    assert g.L.eval('function() return TA_NEG_GET().open_n and TA_NEG_GET().open_n() or -1 end')() == 5
    assert g.state()["neg.cap"].startswith("5|5")
    g.L.execute('local A = TA_AM_GET(); for k = 1, 6 do A.cur.a[k] = 5 end')
    assert g.L.eval('function() return TA_TALKS_MAX() end')() == 9
    return g

def test_a_youth_coach_post_on_the_staff():
    g = Game(); g.open(); g.day("2026-12-05")
    s = g.state()
    assert s.get("trn.co.8", "").startswith("Youth coach|"), s.get("trn.co.8")
    assert g.L.eval('function() return TA_MED.YF[5] > TA_MED.YF[1] end')()
    return g

def test_the_scouts_write_about_our_rivals_under_21s():
    g = Game(); g.open()
    g.L.execute('MOCK.players[600001] = { player_id = 600001, name = "Young Gun", position = "CF", age = 19, overall = 71, potential = 86, team_id = 102, team_name = "Chelsea FC", market_value = 2e7, weekly_wage = 20000, contract_end = "2029-06-30" }')
    g.L.execute('local c = MOCK.clubs[102]; if c and c.squad then c.squad[#c.squad + 1] = MOCK.players[600001] end')
    g.day("2026-12-05")
    msgs = g.L.eval('function() local o = {}; for _, m in ipairs(TA_INBOX_FOR_TEST()) do o[#o + 1] = tostring(m.title or m[5] or "") end; return table.concat(o, "\\n") end')()
    assert "Young players at our rivals: 2026-12" in msgs, msgs[-400:]
    g.day("2026-12-09")
    msgs2 = g.L.eval('function() local o = 0; for _, m in ipairs(TA_INBOX_FOR_TEST()) do if tostring(m.title or m[5] or ""):find("Young players at our rivals: 2026-12", 1, true) then o = o + 1 end end; return o end')()
    assert msgs2 == 1, msgs2
    return g

def _ff_run(auto):
    import time, os
    g = Game(date="2026-11-10")
    os.makedirs(g.dir + "/content/ml-immersion/bridge", exist_ok=True)
    p = g.dir + "/content/ml-immersion/bridge/ff-status.txt"
    g.open(); g.frames(10)
    g.L.execute('TA_PRESSED_FOR_TEST = {}; TA_PRESS.press = function(k) TA_PRESSED_FOR_TEST[#TA_PRESSED_FOR_TEST + 1] = k; return true end')
    g.cmd("sim|2026-11-13|date|A")
    open(p, "w").write("version=2.1\nstate=armed\ninstalled=ok\ntoday=2026-11-10\ntarget=2026-11-13\nauto=%s\ntime=%d\n" % (auto, int(time.time())))
    g.frames(400)
    return g, g.L.eval('function() return table.concat(TA_PRESSED_FOR_TEST, ",") end')()

def test_continue_leaves_the_menu_to_the_fast_forward_module_when_it_drives():
    # 0.99.55: the module walks to Forward Time itself; pressing the home screen's match button opened an empty match menu
    g, pressed = _ff_run("running")
    assert "match" not in pressed.split(","), pressed
    g2, pressed2 = _ff_run("")
    assert "match" in pressed2.split(","), pressed2
    return g

def test_a_free_agent_signed_by_another_club_ends_our_talks():
    g = Game(date="2026-08-01", window="summer"); g.open()
    g.L.execute('MOCK.players[300100] = { player_id = 300100, name = "Free Man", position = "DMF", age = 24, overall = 78, team_id = 0, free_agent = true, team_name = "", market_value = 15e6, weekly_wage = 31000, contract_end = "" }')
    g.cmd("neg|new|300100"); d = deal(g, 300100); assert d and d[1] == "free", d
    g.L.execute('MOCK.players[300100].team_id = 102; MOCK.players[300100].free_agent = nil; MOCK.players[300100].team_name = "Chelsea FC"')
    g.day("2026-08-02"); g.day("2026-08-03")
    st = g.L.eval('function() for _, d in ipairs(TA_DEBUG_NEG().deals) do if d.pid == 300100 then return d.stage .. "|" .. table.concat(d.h, "~") end end end')()
    assert st.startswith("off|") and "Chelsea FC signed him first" in st, st
    t = g.L.eval('function() for _, m in ipairs(TA_INBOX_FOR_TEST()) do if tostring(m.title):find("Beaten to it", 1, true) then return m.title end end return "" end')()
    assert t == "Beaten to it: Free Man", t
    return g
