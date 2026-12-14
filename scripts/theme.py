# Recolours every graphic into a theme. Usage: python scripts/theme.py <out_dir> <theme>
import sys, os, re, shutil, colorsys, base64, math
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw

THEMES = {
  # name: primary, accent, deep, hue for backgrounds, bg saturation factor
  "graphite": ("#f59e0b", "#fcd34d", "#78350f", 30, 0.10),
  "forest":   ("#8fbf6a", "#e9dcb5", "#2f4a2a", 110, 0.35),
  "terracotta": ("#e07a5f", "#f2cc8f", "#3d405b", 225, 0.45),
  "mono":     ("#ef4444", "#f4f4f5", "#7f1d1d", 0, 0.0),
  # (the applied theme is Forest & Cream; the others stay here for reference)
}
PRIMARY, ACCENT, DEEP = "#4f8cff", "#22d3ee", "#1d4ed8"
EXTRA = {"#7c3aed": "deep", "#2563eb": "deep"}
# dark backgrounds, borders, muted and light text: keep lightness, change hue
TINTED = "#05070f #0a1230 #07102a #0d1733 #0b1224 #0a0f1d #101a36 #0a1024 #0f1a35 #16213d #091a33 #1f3260 #1d2a48 #8fa3c2 #a9b6cc #6b7a90 #7f8ea8 #5d6b84 #6f7f99 #9cc3ff #cfe0ff #7cc4ff #dbe7ff #e6edf7 #7dd3fc".split()
SRC = 'assets/src/photo-original.webp'  # your original photo (kept out of git)

def hx(c): c = c.lstrip('#'); return tuple(int(c[i:i+2], 16) for i in (0, 2, 4))
def tohex(r, g, b): return '#%02x%02x%02x' % (round(r), round(g), round(b))

def retint(c, hue, satf):
    r, g, b = [v/255 for v in hx(c)]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(hue/360, l, min(1, s*satf))
    return tohex(r*255, g*255, b*255)

def photo(bg, tint, rim):
    im = Image.open(SRC).convert('RGB')
    L = 700; x0 = 540-L//2; y0 = 40; W = 480
    c = im.crop((x0, y0, x0+L, y0+L)).resize((W, W), Image.LANCZOS)
    c = ImageEnhance.Contrast(c).enhance(1.10); c = ImageEnhance.Color(c).enhance(0.92)
    c = c.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    shadow = c.convert('L').point(lambda v: int(max(0, 255-v*1.6)))
    c = Image.composite(Image.blend(c, Image.new('RGB', (W, W), tint), 0.35), c, shadow)
    mask = Image.new('L', (W, W), 0); px = mask.load(); cx, cy = 240, 218
    for y in range(W):
        for x in range(W):
            d = math.hypot((x-cx)/1.05, (y-cy)/1.2)/235
            px[x, y] = int(255*min(1, max(0, (d-0.68)/0.55))**1.4)
    c = Image.composite(Image.new('RGB', (W, W), bg), c, mask)
    rm = Image.new('L', (W, W), 0); dr = ImageDraw.Draw(rm)
    for i in range(60): dr.ellipse((W-160+i*2, -80+i, W+200, W+80), fill=int(i*0.6))
    c = Image.composite(Image.blend(c, Image.new('RGB', (W, W), rim), 0.25), c, rm.filter(ImageFilter.GaussianBlur(30)))
    from io import BytesIO
    b = BytesIO(); c.resize((300, 300), Image.LANCZOS).save(b, 'JPEG', quality=82, optimize=True)
    return base64.b64encode(b.getvalue()).decode()

def build(out, name):
    p, a, d, hue, satf = THEMES[name]
    m = {PRIMARY: p, ACCENT: a, DEEP: d, **{k: d for k in EXTRA}}
    for c in TINTED: m[c] = retint(c, hue, satf)
    rx = re.compile('|'.join(re.escape(k) for k in m), re.I)
    for folder in ("assets", "generated"):
        os.makedirs(f"{out}/{folder}", exist_ok=True)
        for f in os.listdir(folder):
            if not f.endswith(".svg"): continue
            s = open(f"{folder}/{f}", encoding="utf-8").read()
            if f == "btn-linkedin.svg": s = s.replace("#4F8CFF", "#3b82f6")  # keep LinkedIn blue
            s = rx.sub(lambda mo: m[mo.group(0).lower()], s)
            if f == "banner.svg":
                i = s.find('<g filter="url(#blur)">'); j = s.find('</g>', i)
                if i > 0: s = s[:i] + s[i:j].replace('opacity=".55"', 'opacity=".16"').replace('opacity=".35"', 'opacity=".10"') + s[j:]
                s = re.sub(r'data:image/jpeg;base64,[A-Za-z0-9+/=]+',
                           'data:image/jpeg;base64,' + photo(hx(m["#05070f"]), hx(d), hx(p)), s)
            open(f"{out}/{folder}/{f}", "w", encoding="utf-8").write(s)

def colour_map(name):
    p, a, d, hue, satf = THEMES[name]
    m = {PRIMARY: p, ACCENT: a, DEEP: d, **{k: d for k in EXTRA}}
    for c in TINTED: m[c] = retint(c, hue, satf)
    return m

def apply_sources(name, files):
    """Recolour the generator scripts/config so future builds keep the theme."""
    m = colour_map(name); rx = re.compile('|'.join(re.escape(k) for k in m), re.I)
    for f in files:
        s = open(f, encoding="utf-8").read()
        open(f, "w", encoding="utf-8").write(rx.sub(lambda mo: m[mo.group(0).lower()], s))

if __name__ == "__main__":
    if sys.argv[1] == "--apply":   # python scripts/theme.py --apply forest
        build(".", sys.argv[2])
        apply_sources(sys.argv[2], ["scripts/build.mjs", "scripts/buttons.py", "scripts/mix.py", "scripts/designs.py", "profile.config.json"])
    else:
        build(sys.argv[1], sys.argv[2])
