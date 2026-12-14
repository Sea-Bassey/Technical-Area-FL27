"""Finds club emblems inside the game's CPK archives and writes the ones no livecpk folder has as
modules/technical_area/crests/<team id>.png (Technical Area looks there first).
    python cpk_crests.py <game folder> list <id> [<id> ...]     which archive holds e_<id>_*
    python cpk_crests.py <game folder> missing                  every emblem in the archives that no livecpk flag folder has, as PNG
The archives are CRI CPKs: an @UTF table of contents (XOR-masked in some), files optionally CRILAYLA-compressed.
Emblems are DDS (or PNG) textures; Pillow decodes the DDS ones."""
import io, os, re, struct, sys

def unmask(b):
    m, out = 0x655F, bytearray(b)
    for i in range(len(out)):
        out[i] ^= m & 0xFF
        m = (m * 0x4115) & 0xFFFFFFFF
    return bytes(out)

def utf_table(raw):
    if raw[:4] != b"@UTF":
        raw = unmask(raw)
    if raw[:4] != b"@UTF":
        raise ValueError("not a @UTF table")
    b = 8
    rows_off, str_off, data_off = struct.unpack(">H", raw[0x0A:0x0C])[0] + b, struct.unpack(">I", raw[0x0C:0x10])[0] + b, struct.unpack(">I", raw[0x10:0x14])[0] + b
    ncol, roww, nrow = struct.unpack(">H", raw[0x18:0x1A])[0], struct.unpack(">H", raw[0x1A:0x1C])[0], struct.unpack(">I", raw[0x1C:0x20])[0]
    def cstr(o):
        e = raw.index(b"\0", str_off + o)
        return raw[str_off + o:e].decode("utf-8", "replace")
    SZ = {0: 1, 1: 1, 2: 2, 3: 2, 4: 4, 5: 4, 6: 8, 7: 8, 8: 4, 9: 8, 0xA: 4, 0xB: 8}
    FMT = {0: ">B", 1: ">b", 2: ">H", 3: ">h", 4: ">I", 5: ">i", 6: ">Q", 7: ">q", 8: ">f", 9: ">d"}
    def val(t, o):
        if t == 0xA: return cstr(struct.unpack(">I", raw[o:o + 4])[0])
        if t == 0xB: return struct.unpack(">II", raw[o:o + 8])
        return struct.unpack(FMT[t], raw[o:o + SZ[t]])[0]
    cols, p = [], 0x20
    for _ in range(ncol):
        fl = raw[p]; name = cstr(struct.unpack(">I", raw[p + 1:p + 5])[0]); p += 5
        st, t = fl & 0xF0, fl & 0x0F
        const = None
        if st == 0x30:
            const = val(t, p); p += SZ[t]
        cols.append((name, st, t, const))
    rows = []
    for r in range(nrow):
        q, row = rows_off + r * roww, {}
        for name, st, t, const in cols:
            if st == 0x50: row[name] = val(t, q); q += SZ[t]
            elif st == 0x30: row[name] = const
            else: row[name] = None
        rows.append(row)
    return rows

def toc(path):
    with open(path, "rb") as f:
        head = f.read(16)
        if head[:4] != b"CPK ":
            return []
        size = struct.unpack("<Q", head[8:16])[0]
        h = utf_table(f.read(size))[0]
        tocoff, content = h.get("TocOffset") or 0, h.get("ContentOffset") or 0
        if not tocoff:
            return []
        f.seek(tocoff); th = f.read(16); tsize = struct.unpack("<Q", th[8:16])[0]
        rows = utf_table(f.read(tsize))
        base = min(tocoff, content) if content else tocoff
        return [((r.get("DirName") or "") + "/" + (r.get("FileName") or ""), base + r["FileOffset"], r["FileSize"], r.get("ExtractSize") or r["FileSize"]) for r in rows]

def crilayla(data):
    usize, hoff = struct.unpack("<II", data[8:16])
    out = bytearray(usize + 0x100)
    out[:0x100] = data[hoff + 0x10:hoff + 0x110]
    inp, pool, left, done, end = len(data) - 0x100 - 1, 0, 0, 0, 0x100 + usize - 1
    def bits(n):
        nonlocal inp, pool, left
        v = got = 0
        while got < n:
            if left == 0:
                pool, left, inp = data[inp], 8, inp - 1
            k = min(left, n - got)
            v = (v << k) | ((pool >> (left - k)) & ((1 << k) - 1))
            left -= k; got += k
        return v
    while done < usize:
        if bits(1):
            src = end - done + bits(13) + 3
            ln = 3
            for w in (2, 3, 5, 8):
                x = bits(w); ln += x
                if x != (1 << w) - 1: break
            else:
                while True:
                    x = bits(8); ln += x
                    if x != 255: break
            for _ in range(ln):
                out[end - done] = out[src]; src -= 1; done += 1
        else:
            out[end - done] = bits(8); done += 1
    return bytes(out)

def read_file(path, off, size, xsize):
    with open(path, "rb") as f:
        f.seek(off); d = f.read(size)
    return crilayla(d) if d[:8] == b"CRILAYLA" else d

def archives(game):
    for sub in ("download", "Data"):
        p = os.path.join(game, sub)
        if os.path.isdir(p):
            for n in sorted(os.listdir(p)):
                if n.lower().endswith(".cpk") and os.path.getsize(os.path.join(p, n)) > 1024:
                    yield os.path.join(p, n)

EMB = re.compile(r"(?:^|/)e_(\d{6})(_r(?:_[a-z]+)*)?\.(dds|png)$", re.I)

def main():
    game, cmd = sys.argv[1], sys.argv[2]
    if cmd == "list":
        want = {int(x) for x in sys.argv[3:]}
        for a in archives(game):
            try: t = toc(a)
            except Exception as e: print("?", os.path.basename(a), e); continue
            for name, off, size, xs in t:
                m = EMB.search(name)
                if m and int(m.group(1)) in want: print(os.path.basename(a), name, size, xs)
        return
    if cmd == "missing":
        from PIL import Image
        have = set()
        lc = os.path.join(game, "SiderAddons", "livecpk")
        for d in os.listdir(lc):
            fl = os.path.join(lc, d, "common", "render", "symbol", "flag")
            if os.path.isdir(fl):
                for n in os.listdir(fl):
                    m = EMB.search(n)
                    if m: have.add(int(m.group(1)))
        dst = os.path.join(game, "SiderAddons", "modules", "technical_area", "crests")
        os.makedirs(dst, exist_ok=True)
        best = {}
        for a in archives(game):      # later archives win, as in the game; the plain "_r" emblem before the others
            try: t = toc(a)
            except Exception as e: print("?", os.path.basename(a), e); continue
            for name, off, size, xs in t:
                m = EMB.search(name)
                if not m: continue
                tid, suf = int(m.group(1)), (m.group(2) or "").lower()
                if tid in have: continue
                rank = {"_r_l": 0, "_r": 1, "_r_b_l": 2, "_r_b": 3, "_r_w_l": 4, "_r_w": 5}.get(suf, 9)      # the larger "_l" first
                if tid not in best or rank <= best[tid][0]: best[tid] = (rank, a, name, off, size, xs)
        n = 0
        for tid, (rank, a, name, off, size, xs) in sorted(best.items()):
            out = os.path.join(dst, "%d.png" % tid)
            if os.path.exists(out): continue
            try:
                img = Image.open(io.BytesIO(read_file(a, off, size, xs))).convert("RGBA")
                img.save(out); n += 1
            except Exception as e:
                print("could not read", tid, name, e)
        print("wrote %d crests to %s (%d clubs had none in livecpk)" % (n, dst, len(best)))

if __name__ == "__main__":
    main()
