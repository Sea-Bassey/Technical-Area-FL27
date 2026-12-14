# Integrated growth model: the transfer module's season rule (tuner defaults) + Technical Area's training ground (0.59 formulas).
import random, statistics as st, json
DECL = {29:-0.25,30:-0.55,31:-0.8,32:-1.1,33:-1.45,34:-1.85}
PEAK, CLOSE, PLATEAU, DECL_AGE = 26.5, 0.89, 0.2, 28
PLAY = {"regular":1.0,"rotation":0.75,"fringe":0.55,"idle":0.25}
STARTS = {"regular":0.85,"rotation":0.45,"fringe":0.18,"idle":0.04}
CAP_UP, CAP_DOWN = 4.0, -3.0
KIND = {"rest":(0,None),"rec":(0.5,None),"phys":(5,"phys"),"tech":(3,"tech"),"shape":(2,"shape"),"att":(3,"att"),"def":(3,"def"),"set":(1.5,"set"),"prep":(1,None)}
WEEK = ["match","rec","phys","def","tech","set","prep"]          # the assistant's ordinary week
IM = {"light":0.8,"normal":1.0,"hard":1.25}
CF = {1:0.5,2:0.8,3:1.1,4:1.25,5:1.5}
def age_gain(a): return 1.4 if a<=21 else 1.15 if a<=24 else 0.9 if a<=28 else 0.6 if a<=31 else 0.35
def base_delta(age, ovr, pot, role, rng):
    if age < PEAK:
        frac = 1 - (1-CLOSE) ** (1/max(1.0, PEAK-age))
        d = max(0, pot-ovr) * frac * PLAY[role]
        if role == "idle" and age <= 23: d -= 0.1
    elif age < DECL_AGE: d = max(0, pot-ovr) * PLATEAU * PLAY[role]
    else: d = DECL.get(int(age), -1.85 if age > 34 else 0) * (1.0 if role in ("regular","rotation") else 1.15)
    return d + rng.gauss(0, 0.35)
def season_training(age, role, stars, inten, focus_match, wl, rng, days=300):
    """One season on the training ground. Returns steps earned, mean sharpness, mean tiredness, days lost to training injuries, form ups, form downs."""
    fat, sharp, pts, steps, lost, out, ups, downs, chron = 25.0, 60.0, 0.0, 0, 0, 0, 0, 0, 45.0
    fs, ss, n = 0.0, 0.0, 0
    for d in range(days):
        k = WEEK[d % 7]
        rec = 3.9 + (1 if age < 24 else -1 if age > 31 else 0) + stars["fit"]*0.6 + fat*0.12
        load = 0.0
        if out > 0: out -= 1; lost += 1; rec += 2
        elif k == "match":
            if rng.random() < STARTS[role]: load = 9; sharp += 8
        else:
            L, grp = KIND[k]
            load = L * IM[inten] * wl
            if k == "rest": rec += 4
            if k == "rec": rec += 6
            if load > 0.6: sharp += 1.5 + load*0.5
            if focus_match is not None and wl > 0 and k != "rest":
                m = focus_match.get(k, 0)
                cq = stars["ses"]
                pts += (m*load*0.8 + 0.5) * CF[cq] * age_gain(age) * max(0.3, min(1, 1 - (fat-55)/43))
                if pts >= 100: pts -= 100; steps += 1
                load += 0.5
            if load > 0.6:
                risk = 0.0004*load*(1+max(0,fat-55)/18)**2.2*(1+max(0,chron-60)/25)*(1.3 if age>30 else 1)*(1-0.05*stars["fit"])
                if rng.random() < risk: out = 3 + int(rng.random()*rng.random()*25)
        chron = chron*0.93 + load
        fat = min(100, max(0, fat + load*3.5 - rec)); sharp = min(100, max(0, sharp*0.955))
        fs += fat; ss += sharp; n += 1
        if d % 7 == 6 and out == 0:
            score = (sharp-60)/40 - max(0, fat-60)/30
            if fat > 80 and rng.random() < 0.35: downs += 1
            elif rng.random() < min(0.45, max(0, 0.08+0.22*score)): ups += 1
    return steps, ss/n, fs/n, lost, ups, downs
FOCUS = {"phys":1,"tech":1,"att":0.6,"def":0,"set":0,"shape":0.5}     # a typical focus: trained fully by two sessions of the week, half by a third
REGIMES = {
 "A none (transfer module alone)": None,
 "B poor: 1-star coaches, light, no focus": dict(stars=dict(fit=1,ses=1), inten="light", focus=None, wl=1.0),
 "C default: 3-star, normal, assistant": dict(stars=dict(fit=3,ses=3), inten="normal", focus=FOCUS, wl=1.0),
 "D elite: 5-star, normal, focus": dict(stars=dict(fit=5,ses=5), inten="normal", focus=FOCUS, wl=1.0),
 "E elite hard: 5-star, hard, extra work": dict(stars=dict(fit=5,ses=5), inten="hard", focus=FOCUS, wl=1.3),
 "F overworked: 2-star, hard, extra work": dict(stars=dict(fit=2,ses=2), inten="hard", focus=FOCUS, wl=1.3),
}
STEP_OVR = 0.30          # one step = +1 on two or three abilities of the group = about this much overall, given at once
REF_STEPS = 5.0
def tq(steps, sharp, fat, lost):
    """training quality 0..1 for the season"""
    q = 0.45*min(1, steps/REF_STEPS) + 0.30*min(1, max(0, (sharp-35)/40)) + 0.25*max(0, 1 - max(0, fat-35)/40) - min(0.3, lost/120)
    return max(0, min(1, q))
def career(age, ovr, pot, role, regime, seasons, rng):
    traj, log = [ovr], []
    for s in range(seasons):
        b = base_delta(age, ovr, pot, role, rng)
        if regime is None: d = max(CAP_DOWN, min(CAP_UP, b)); log.append((0, 0, 0, 0, 0, 0, d, 0))
        else:
            steps, sharp, fat, lost, ups, downs = season_training(age, role, regime["stars"], regime["inten"], regime["focus"], regime["wl"], rng)
            q = tq(steps, sharp, fat, lost)
            if b >= 0: d = b * (0.85 + 0.30*q) - 1.0*max(0, 1 - steps/3.0)      # no individual work at all: about a point lost
            else: d = b * (1.10 - 0.30*q)
            bonus = (1.0 if q >= 0.85 else 0.5 if q >= 0.7 else 0) if age <= 23 else 0
            cap = CAP_UP + bonus
            room = max(0, pot + (1 if bonus >= 1 else 0) - ovr)                      # nobody trains past his ceiling (+1 for the very best work)
            if age < PEAK:
                asreg = max(0, pot-ovr) * (1 - (1-CLOSE) ** (1/max(1.0, PEAK-age)))  # what a regular would have gained
                floor = min(steps*STEP_OVR, 0.6*asreg)                               # steps stand in for matches, up to 60% of a regular's season
                d = min(cap, room, max(d, floor))
            elif age >= DECL_AGE: d = max(CAP_DOWN, d + min(steps*STEP_OVR, 0.6)*0.5)  # an old player's steps only slow the slide
            else: d = min(cap, room, d)
            log.append((steps, sharp, fat, lost, ups, downs, d, q))
        ovr = min(99, ovr + d); age += 1; traj.append(ovr)
    return traj, log
ARCH = [("Wonderkid, plays every week", 17, 68, 88, "regular"), ("Wonderkid, on the bench", 17, 68, 88, "idle"), ("Prospect, rotation", 19, 70, 80, "rotation"),
        ("Late developer, regular", 22, 72, 79, "regular"), ("Prime regular", 25, 82, 84, "regular"), ("Veteran regular", 31, 84, 84, "regular"), ("Veteran fringe", 33, 80, 80, "fringe")]
def run(N=200, seasons=6):
    out = {}
    for name, age, ovr, pot, role in ARCH:
        out[name] = {}
        for rn, reg in REGIMES.items():
            rng = random.Random(hash((name, rn)) & 0xffffffff)
            T, L = [], []
            for _ in range(N):
                t, l = career(age, ovr, pot, role, reg, seasons, rng); T.append(t); L.append(l)
            m = [st.mean(t[i] for t in T) for i in range(seasons+1)]
            best = st.mean(max(l[i][6] for i in range(seasons)) for l in L)
            first = [l[0] for l in L]
            out[name][rn] = dict(mean=[round(x,1) for x in m], first_season=round(st.mean(f[6] for f in first),2), best_season=round(best,2), over4=round(100*st.mean(1 if any(x[6] > 4.001 for x in l) else 0 for l in L),1),
                                 steps=round(st.mean(f[0] for f in first),1), sharp=round(st.mean(f[1] for f in first)), fat=round(st.mean(f[2] for f in first)), lost=round(st.mean(f[3] for f in first),1),
                                 ups=round(st.mean(f[4] for f in first),1), downs=round(st.mean(f[5] for f in first),1), tq=round(st.mean(f[7] for f in first),2))
    return out
if __name__ == "__main__":
    r = run(); json.dump(r, open("out.json","w"), indent=1)
    for name in r:
        print("\n##", name)
        for rn, x in r[name].items(): print("%-42s %s | y1 %+.2f best %+.2f >4: %4.1f%% | steps %.1f sharp %d tired %d lost %.1f up %.1f down %.1f tq %.2f" % (rn, x["mean"], x["first_season"], x["best_season"], x["over4"], x["steps"], x["sharp"], x["fat"], x["lost"], x["ups"], x["downs"], x["tq"]))
