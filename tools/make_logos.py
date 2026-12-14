"""Sponsor logos and free agent badge options, with the image call from make_scenes.py.
python make_logos.py sponsors          every sponsor in ..\\sponsors\\sponsors.txt without a logo yet -> ..\\sponsors\\sNN.png
python make_logos.py refit             older square logos onto the 512x256 canvas
python make_logos.py badges            two free agent badge options -> ..\\crests\\review\\fa_option_2.png, fa_option_3.png
The model is LOGO_MODEL (default gemini-3.1-flash-image). Files that exist are kept. The plain background is cut away.
"""
import os, sys, io, time
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import make_scenes as ms
from PIL import Image

def cut(img, size):
    im = Image.open(io.BytesIO(img)).convert("RGBA")
    w, h = im.size; px = im.load()
    def bg(p): return p[0] > 150 and p[2] > 150 and p[1] < 120 and abs(p[0] - p[2]) < 90      # magenta-ish
    seen = set(); stack = [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2)]
    while stack:
        x, y = stack.pop()
        if (x, y) in seen or x < 0 or y < 0 or x >= w or y >= h: continue
        seen.add((x, y))
        if not bg(px[x, y]): continue
        px[x, y] = (0, 0, 0, 0)
        stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    for y in range(h):                                   # magenta left inside letters (counters of o, a, e)
        for x in range(w):
            if bg(px[x, y]): px[x, y] = (0, 0, 0, 0)
    return fit(im, size)

def fit(im, size):
    """Cut to the drawing and centre it on a clear canvas: size = (w, h), or one number for a square."""
    w, h = size if isinstance(size, tuple) else (size, size)
    box = im.getbbox()
    if box: im = im.crop(box)
    k = min(w / im.size[0], h / im.size[1])
    im = im.resize((max(1, int(im.size[0] * k)), max(1, int(im.size[1] * k))), Image.LANCZOS)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); out.paste(im, ((w - im.size[0]) // 2, (h - im.size[1]) // 2))
    return out

def make(prompt, out, size, model, method, key):
    if os.path.exists(out): return
    for tries in range(3):
        try:
            cut(ms.generate(prompt, model, method, key, ""), size).save(out); print("made", out, flush=True); time.sleep(4); return
        except Exception as e:
            print("try", tries + 1, "failed", out, ":", e, flush=True); time.sleep(60 if "429" in str(e) else 8)

BG = " The background is one flat solid pure magenta colour (#FF00FF) edge to edge. No shadow, no gradient, no mockup, no frame."

def main():
    key = os.environ.get("GEMINI_API_KEY", "")
    if not key: sys.exit("GEMINI_API_KEY is not set")
    model, method = ms.pick_model(key, os.environ.get("LOGO_MODEL", "gemini-3.1-flash-image"))
    root = os.path.dirname(here)
    sdir = os.path.join(root, "sponsors")
    if "refit" in sys.argv:                      # the first logos were square: the same picture on the 512x256 canvas
        for f in sorted(os.listdir(sdir)):
            if f.startswith("s") and f.endswith(".png"):
                im = Image.open(os.path.join(sdir, f)).convert("RGBA")
                if im.size != (512, 256): fit(im, (512, 256)).save(os.path.join(sdir, f)); print("refit", f, flush=True)
    if "sponsors" in sys.argv:
        for line in open(os.path.join(sdir, "sponsors.txt"), encoding="utf-8"):
            if not line.strip() or line.startswith("#"): continue
            v = line.strip().split("|"); sid, name, what = v[0], v[1], v[2]
            style = v[4] if len(v) > 4 and v[4] else ("a simple bold symbol on the left and the name in a clean sans-serif on the right, on one line, "
                                                      "two or three flat colours")
            dark = len(v) > 5 and v[5]              # a coloured tile: the logo is drawn light, to sit on that colour
            tone = ("The logo is drawn only in the light colours named, because it will sit on a dark #%s background." % v[5]) if dark \
                else "Flat colours, dark enough to read on white."
            make("A polished, professional flat vector company logo for an invented brand called \"%s\", %s. Design: %s. The name \"%s\" is spelled exactly "
                 "like that and is the only writing. %s No magenta or pink in the logo. It must not look like any real company's logo."
                 % (name, what, style, name, tone) + BG, os.path.join(sdir, "s%02d.png" % int(sid)), (512, 256), model, method, key)
    if "badges" in sys.argv:
        os.makedirs(os.path.join(root, "crests", "review"), exist_ok=True)
        opts = {2: "A round football club crest for the players without a club: an open door with a football in the doorway, a laurel branch around the edge, "
                   "colours slate grey, white and teal.",
                3: "A shield football club crest for the players without a club: a football boot with its laces untied above a broken chain link, "
                   "colours charcoal, off white and amber, a thin double outline."}
        for k, what in opts.items():
            make("A football club crest, flat vector emblem, bold simple shapes, thick clean outline, centred, filling most of the frame. " + what
                 + " No text, no letters, no numbers, no words." + BG, os.path.join(root, "crests", "review", "fa_option_%d.png" % k), 256, model, method, key)

if __name__ == "__main__":
    main()
