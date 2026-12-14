"""Competition logos (emblemLc, emb_NNNN) that are inside the game's CPK archives and in no livecpk folder, written as
modules/technical_area/comps/emb_NNNN.png (Technical Area looks there after the livecpk folders).
    python cpk_emblems.py <game folder> list       every emblemLc file in the archives, and whether a livecpk folder has it
    python cpk_emblems.py <game folder> missing    write the ones no livecpk folder has
The numbers are the game's emblem numbers, not competition ids: comp_logo() in ta.cpp maps one to the other."""
import io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cpk_crests import toc, read_file, archives

EMB = re.compile(r"(?:^|/)emblemLc/emb_(\d{4})((?:_[a-z]+)*)\.(dds|png)$", re.I)
RANK = {"_ll": 0, "_l": 1, "_w_ll": 2, "_b_ll": 3, "_w_l": 4, "_b_l": 5}      # the largest plain picture first, as comp_logo reads them

def loose(game):
    have = set()
    lc = os.path.join(game, "SiderAddons", "livecpk")
    for d in os.listdir(lc):
        e = os.path.join(lc, d, "common", "render", "symbol", "emblemLc")
        if os.path.isdir(e):
            for n in os.listdir(e):
                m = re.match(r"emb_(\d{4})", n)
                if m: have.add(int(m.group(1)))
    return have

def found(game):
    best = {}
    for a in archives(game):      # later archives win, as in the game
        try: t = toc(a)
        except Exception as e: print("?", os.path.basename(a), e); continue
        for name, off, size, xs in t:
            m = EMB.search(name)
            if not m: continue
            num, rank = int(m.group(1)), RANK.get((m.group(2) or "").lower(), 9)
            if num not in best or rank <= best[num][0]: best[num] = (rank, a, name, off, size, xs)
    return best

def main():
    game, cmd = sys.argv[1], sys.argv[2]
    have, best = loose(game), found(game)
    if cmd == "list":
        for num, (rank, a, name, off, size, xs) in sorted(best.items()):
            print(num, "loose" if num in have else "archive", os.path.basename(a), name)
        return
    if cmd == "missing":
        from PIL import Image
        dst = os.path.join(game, "SiderAddons", "modules", "technical_area", "comps")
        os.makedirs(dst, exist_ok=True)
        n = 0
        for num, (rank, a, name, off, size, xs) in sorted(best.items()):
            if num in have: continue
            out = os.path.join(dst, "emb_%04d.png" % num)
            try:
                Image.open(io.BytesIO(read_file(a, off, size, xs))).convert("RGBA").save(out); n += 1
            except Exception as e:
                print("could not read", num, name, e)
        print("wrote %d logos to %s (%d emblems were only in the archives)" % (n, dst, len([k for k in best if k not in have])))

if __name__ == "__main__":
    main()
