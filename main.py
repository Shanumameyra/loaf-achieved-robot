#!/usr/bin/env python3
"""Loaf Achieved - a flour-dusted kitchen robot hoists its first sourdough.
Offline, deterministic Pillow drawing, supersampled 2x then downscaled."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (250, 231, 199))
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(20261215)

def sc(v):
    return [x * S for x in v] if isinstance(v, (list, tuple)) else v * S

def ell(box, **kw): d.ellipse(sc(box), **kw)
def rr(box, r, **kw): d.rounded_rectangle(sc(box), radius=r * S, **kw)
def poly(pts, **kw): d.polygon([(x * S, y * S) for x, y in pts], **kw)
def line(pts, fill, w): d.line([(x * S, y * S) for x, y in pts], fill=fill, width=int(w * S), joint="curve")
def arc(box, a0, a1, fill, w): d.arc(sc(box), a0, a1, fill=fill, width=int(w * S))
def rect(box, **kw): d.rectangle(sc(box), **kw)

# ---- warm kitchen wall: vertical gradient + soft arch of window light ----
for y in range(1024):
    t = y / 1024
    c = (int(252 - 26 * t), int(236 - 44 * t), int(205 - 58 * t))
    rect([0, y, 1024, y + 1], fill=c)
# tiled backsplash band
for tx in range(0, 1024, 128):
    for ty in range(560, 800, 80):
        rr([tx + 5, ty + 5, tx + 123, ty + 75], 10, fill=(246, 222, 188, 110),
           outline=(226, 190, 148, 90), width=2 * S)
# arched window glow behind the hero
glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.rounded_rectangle(sc([212, 58, 812, 812]), radius=300 * S, fill=(255, 248, 220, 165))
glow = glow.filter(ImageFilter.GaussianBlur(26 * S))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
rr([252, 92, 772, 792], 260, outline=(238, 205, 160, 140), width=5 * S)
# sun rays fanning from behind the loaf
for ang in range(-70, 75, 14):
    a = math.radians(ang - 90)
    line([(512, 300), (512 + 430 * math.cos(a), 300 + 430 * math.sin(a))],
         (255, 226, 150, 42), 16)

# ---- hanging pans + shelf jars (kept to the edges, uncluttered) ----
def pan(cx, cy, r, col):
    line([(cx, 0), (cx, cy - r)], (150, 116, 84, 255), 5)
    ell([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(120, 86, 58), width=4 * S)
    ell([cx - r * .68, cy - r * .68, cx + r * .68, cy + r * .68], fill=(255, 255, 255, 46))
pan(96, 196, 58, (196, 122, 82))
pan(176, 128, 42, (140, 170, 158))
rect([806, 238, 1006, 254], fill=(166, 112, 70))
for jx, jh, jc in [(826, 74, (232, 178, 96)), (884, 96, (198, 96, 74)), (946, 64, (150, 178, 140))]:
    rr([jx, 238 - jh, jx + 46, 238], 12, fill=jc)
    rr([jx - 3, 232 - jh, jx + 49, 244 - jh], 6, fill=(120, 80, 52))
    rr([jx + 8, 214 - jh, jx + 20, 228], 6, fill=(255, 255, 255, 70))
# string of warm bulbs across the top
pts = [(x, 26 + 34 * math.sin(x / 1024 * math.pi)) for x in range(0, 1025, 32)]
line(pts, (150, 110, 76, 200), 3)
for bx in range(64, 1024, 128):
    by = 26 + 34 * math.sin(bx / 1024 * math.pi)
    ell([bx - 17, by + 2, bx + 17, by + 36], fill=(255, 214, 120, 90))
    ell([bx - 9, by + 6, bx + 9, by + 28], fill=(255, 226, 150))

# ---- counter ----
rect([0, 792, 1024, 1024], fill=(176, 118, 74))
rect([0, 792, 1024, 824], fill=(205, 148, 96))
for px in range(0, 1024, 170):
    line([(px, 824), (px - 40, 1024)], (150, 96, 58, 160), 4)
line([(0, 824), (1024, 824)], (140, 90, 54), 4)
# soft hero shadow on the counter
sh = Image.new("RGBA", (W, W), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse(sc([286, 884, 748, 962]), fill=(90, 50, 26, 110))
img.paste(Image.alpha_composite(img.convert("RGBA"),
          sh.filter(ImageFilter.GaussianBlur(14 * S))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# ---- side props: tipped flour sack (left), egg bowl + rolling pin (right) ----
poly([(96, 896), (118, 782), (196, 768), (228, 806), (214, 896)], fill=(238, 222, 192),
     outline=(196, 164, 120), width=4 * S)
poly([(118, 782), (196, 768), (206, 800), (128, 812)], fill=(255, 252, 244))
ell([196, 866, 330, 912], fill=(255, 253, 247))          # spilled flour puddle
ell([238, 884, 352, 916], fill=(255, 253, 247))
for fx, fy in [(150, 838), (176, 856), (138, 868)]:
    ell([fx, fy, fx + 14, fy + 10], fill=(255, 255, 255, 200))
rr([128, 822, 196, 856], 8, outline=(198, 96, 74), width=4 * S)   # sack label patch
arc([140, 824, 184, 852], 200, 340, (198, 96, 74), 5)              # wheat-ish mark
line([(162, 852), (162, 830)], (198, 96, 74), 4)
# bowl of eggs
d.pieslice(sc([788, 786, 956, 914]), 0, 180, fill=(120, 160, 168))
arc([788, 786, 956, 914], 0, 180, (88, 126, 134), 6)
for ex, ey in [(830, 822), (872, 808), (914, 824)]:
    ell([ex - 24, ey - 30, ex + 24, ey + 26], fill=(252, 240, 220),
        outline=(214, 188, 156), width=3 * S)
# rolling pin resting in front right
line([(716, 952), (928, 922)], (222, 178, 126), 34)
line([(688, 956), (722, 951)], (166, 112, 70), 15)
line([(924, 923), (962, 918)], (166, 112, 70), 15)
ell([700, 934, 820, 958], fill=(255, 253, 247, 170))     # flour smear

# ---- robot legs + feet ----
for lx in (430, 548):
    rr([lx, 806, lx + 46, 886], 18, fill=(120, 168, 160), outline=(84, 124, 118), width=4 * S)
    ell([lx - 16, 876, lx + 72, 914], fill=(198, 96, 74), outline=(150, 66, 48), width=4 * S)
    ell([lx - 2, 882, lx + 34, 896], fill=(255, 255, 255, 90))
# flour footprints wandering in
for fx, fy, fa in [(300, 946, -18), (352, 968, 12), (660, 962, -10), (716, 942, 16)]:
    fp = Image.new("RGBA", (90 * S, 60 * S), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fp)
    fd.ellipse([8 * S, 14 * S, 62 * S, 46 * S], fill=(255, 253, 247, 190))
    for t in range(3):
        fd.ellipse([(58 + t * 2) * S, (8 + t * 15) * S, (76 + t * 2) * S, (22 + t * 15) * S],
                   fill=(255, 253, 247, 190))
    img.paste(fp.rotate(fa, expand=True, resample=Image.BICUBIC), (fx * S, fy * S),
              fp.rotate(fa, expand=True, resample=Image.BICUBIC))
d = ImageDraw.Draw(img, "RGBA")

# ---- body: round mint shell + floury apron ----
rr([356, 556, 668, 848], 120, fill=(154, 198, 186), outline=(96, 142, 132), width=6 * S)
ell([392, 584, 500, 700], fill=(255, 255, 255, 60))       # shell sheen
poly([(416, 612), (608, 612), (642, 838), (382, 838)], fill=(255, 251, 240),
     outline=(214, 196, 168), width=4 * S)               # apron
line([(416, 612), (452, 566)], (214, 196, 168), 10)      # apron straps
line([(608, 612), (572, 566)], (214, 196, 168), 10)
rr([452, 730, 572, 816], 16, outline=(214, 196, 168), width=4 * S)  # pocket
# little heart patch on the pocket
poly([(512, 786), (486, 758), (512, 742), (538, 758)], fill=(224, 108, 92))
ell([484, 742, 514, 768], fill=(224, 108, 92)); ell([510, 742, 540, 768], fill=(224, 108, 92))
# flour handprint + dusting on the apron (the lost fight, Exhibit A)
ell([428, 648, 470, 690], fill=(255, 255, 255, 235))
for hx, hy in [(424, 636), (440, 626), (458, 628), (472, 640)]:
    ell([hx, hy, hx + 13, hy + 22], fill=(255, 255, 255, 235))
for _ in range(46):
    fx, fy = rng.uniform(396, 628), rng.uniform(624, 830)
    r = rng.uniform(2, 7)
    ell([fx - r, fy - r, fx + r, fy + r], fill=(255, 255, 255, rng.randint(90, 200)))

# ---- arms hoisted high, mitten hands gripping the board ----
for sx, hx, hy in [(382, 268, 292), (642, 756, 318)]:
    line([(sx, 620), ((sx + hx) / 2 - (26 if sx < 512 else -26), 478), (hx, hy + 26)],
         (96, 142, 132), 44)
    line([(sx, 620), ((sx + hx) / 2 - (26 if sx < 512 else -26), 478), (hx, hy + 26)],
         (154, 198, 186), 32)
    ell([hx - 34, hy - 8, hx + 34, hy + 52], fill=(244, 178, 120),
        outline=(196, 132, 82), width=4 * S)             # mitten hand
    for f in (-20, 0, 20):
        ell([hx + f - 10, hy - 26, hx + f + 10, hy + 4], fill=(244, 178, 120),
            outline=(196, 132, 82), width=3 * S)         # fingers over the rim
    ell([hx - 22, hy + 6, hx + 6, hy + 30], fill=(255, 255, 255, 170))  # floury palm

# ---- head: cream shell, dark face screen, one proud squint ----
rr([368, 376, 656, 600], 96, fill=(250, 240, 220), outline=(196, 168, 132), width=6 * S)
ell([344, 462, 386, 536], fill=(198, 96, 74), outline=(150, 66, 48), width=4 * S)  # ear caps
ell([638, 462, 680, 536], fill=(198, 96, 74), outline=(150, 66, 48), width=4 * S)
ell([356, 482, 376, 516], fill=(255, 214, 150)); ell([648, 482, 668, 516], fill=(255, 214, 150))
rr([398, 404, 626, 568], 76, fill=(38, 64, 66))
rr([398, 404, 626, 568], 76, outline=(24, 44, 46), width=4 * S)
ell([420, 418, 520, 470], fill=(255, 255, 255, 34))       # screen sheen
# left eye: big, glowing, hopeful
ell([428, 448, 492, 520], fill=(255, 196, 84))
ell([428, 448, 492, 520], outline=(255, 226, 150), width=5 * S)
ell([446, 468, 476, 504], fill=(70, 44, 20))
ell([452, 458, 470, 478], fill=(255, 255, 255))
ell([470, 492, 480, 504], fill=(255, 255, 255, 220))
# right eye: squinting shut with pride (glowing crescent)
arc([528, 446, 600, 512], 18, 162, (255, 196, 84), 15)
arc([536, 452, 592, 504], 24, 156, (255, 232, 170), 6)
# raised proud brows
arc([424, 420, 496, 466], 195, 330, (255, 214, 150), 9)
arc([530, 414, 602, 460], 205, 340, (255, 214, 150), 9)
# open delighted grin
d.pieslice(sc([462, 492, 566, 580]), 8, 172, fill=(120, 52, 44))
arc([462, 492, 566, 580], 8, 172, (255, 214, 150), 7)
ell([490, 544, 540, 570], fill=(232, 120, 110))          # tongue
rr([490, 536, 540, 550], 7, fill=(255, 252, 244))        # top teeth
# rosy cheeks + flour splat across the forehead (lost fight, Exhibit B)
ell([410, 516, 462, 548], fill=(240, 140, 116, 190))
ell([566, 512, 618, 544], fill=(240, 140, 116, 190))
ell([470, 382, 556, 424], fill=(255, 255, 255, 240))
for fx, fy, fr in [(452, 398, 16), (566, 402, 14), (508, 372, 18), (486, 414, 12), (540, 420, 11)]:
    ell([fx - fr, fy - fr * .7, fx + fr, fy + fr * .7], fill=(255, 255, 255, 235))
for _ in range(26):
    fx, fy = rng.uniform(380, 646), rng.uniform(384, 592)
    r = rng.uniform(1.5, 5)
    ell([fx - r, fy - r, fx + r, fy + r], fill=(255, 255, 255, rng.randint(80, 190)))
# antenna with a wheat stalk, bent under its own enthusiasm
line([(452, 382), (410, 330), (366, 308)], (150, 116, 84), 8)
for i in range(5):
    gx, gy = 366 - i * 12, 308 - i * 10
    ell([gx - 10, gy - 22, gx + 14, gy + 8], fill=(232, 186, 96),
        outline=(196, 148, 66), width=3 * S)
    ell([gx - 26, gy - 12, gx - 2, gy + 14], fill=(240, 200, 112),
        outline=(196, 148, 66), width=3 * S)

# ---- THE LOAF: lopsided, sagging right, on a tilted board (rotated layer) ----
layer = Image.new("RGBA", (760 * S, 470 * S), (0, 0, 0, 0))
L = ImageDraw.Draw(layer)
def lell(b, **kw): L.ellipse([v * S for v in b], **kw)
def lpoly(p, **kw): L.polygon([(x * S, y * S) for x, y in p], **kw)
def lline(p, fill, w): L.line([(x * S, y * S) for x, y in p], fill=fill, width=int(w * S), joint="curve")
def larc(b, a0, a1, fill, w): L.arc([v * S for v in b], a0, a1, fill=fill, width=int(w * S))
# board
lell([30, 336, 730, 412], fill=(186, 132, 82), outline=(140, 92, 54), width=5 * S)
lell([58, 348, 702, 398], fill=(208, 156, 102))
for gy in (362, 378, 390):
    lline([(90, gy), (380, gy - 6), (672, gy)], (178, 124, 76, 170), 4)
lell([150, 362, 610, 390], fill=(255, 253, 247, 95))     # flour on the board
# loaf body: tall proud dome on the left, melting sag on the right
loaf = [(120, 356), (108, 268), (150, 186), (236, 128), (348, 104), (458, 122),
        (548, 168), (612, 232), (646, 306), (638, 372), (596, 404), (540, 392),
        (512, 356), (420, 368), (300, 366), (196, 364)]
def smooth(pts, n=14):
    out = []
    m = len(pts)
    for i in range(m):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % m], pts[(i+2) % m]
        for j in range(n):
            t = j / n
            out.append(tuple(0.5*((2*p1[k]) + (-p0[k]+p2[k])*t +
                (2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t*t + (-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t**3)
                for k in (0, 1)))
    return out
lpoly(smooth(loaf), fill=(206, 138, 70), outline=(156, 94, 44), width=6 * S)
# crust shading bands
lpoly([(120, 356), (108, 268), (150, 186), (196, 150), (176, 268), (196, 364)],
      fill=(226, 162, 92, 200))
lpoly([(548, 168), (612, 232), (646, 306), (638, 372), (596, 404), (560, 360), (540, 240)],
      fill=(182, 112, 54, 210))                          # sagging side, darker
lell([210, 128, 470, 230], fill=(238, 184, 110, 190))    # golden crown light
# the droop: a tongue of dough sliding off the board edge
lpoly(smooth([(588, 322), (648, 326), (660, 386), (640, 432), (606, 438), (588, 396)]),
      fill=(196, 124, 60), outline=(156, 94, 44), width=5 * S)
# scoring slashes opening pale
for sx, sy, ln in [(228, 196, 120), (330, 162, 132), (436, 178, 112)]:
    curve = [(sx + ln * t / 12, sy + 24 - 34 * math.sin(math.pi * t / 12)) for t in range(13)]
    lline(curve, (156, 94, 44), 17)
    lline([(x, y - 2) for x, y in curve], (250, 228, 184), 11)
# flour dusting on top + speckles
for _ in range(70):
    fx, fy = rng.uniform(140, 600), rng.uniform(112, 250)
    if fy < 250 - abs(fx - 370) * .28:
        r = rng.uniform(2, 8)
        lell([fx - r, fy - r * .6, fx + r, fy + r * .6], fill=(255, 252, 244, rng.randint(90, 210)))
# steam curls of triumph
for sx in (250, 380, 500):
    pts = [(sx + 22 * math.sin(t / 26), 96 - t) for t in range(0, 86, 6)]
    lline(pts, (255, 255, 255, 170), 9)
layer = layer.rotate(-7, expand=True, resample=Image.BICUBIC)   # board tips downhill
layer = layer.resize((int(layer.width * .86), int(layer.height * .86)), Image.LANCZOS)
img.paste(layer, (176 * S, -34 * S), layer)
d = ImageDraw.Draw(img, "RGBA")
# fingertips re-gripping the board rim in front
for hx, hy in [(268, 284), (756, 310)]:
    for f in (-20, 0, 20):
        ell([hx + f - 10, hy - 24, hx + f + 10, hy + 8], fill=(244, 178, 120),
            outline=(196, 132, 82), width=3 * S)

# ---- flour puffs, falling dust, sparkles of pride ----
for cx, cy, cr in [(206, 470, 32), (822, 486, 38), (196, 640, 28), (836, 668, 30), (700, 250, 24)]:
    for ox, oy, orr in [(0, 0, cr), (-cr * .7, 8, cr * .66), (cr * .7, 10, cr * .6), (0, -cr * .5, cr * .62)]:
        ell([cx + ox - orr, cy + oy - orr * .78, cx + ox + orr, cy + oy + orr * .78],
            fill=(255, 253, 247, 205))
for _ in range(90):
    fx, fy = rng.uniform(60, 964), rng.uniform(90, 900)
    r = rng.uniform(1.5, 4.5)
    ell([fx - r, fy - r, fx + r, fy + r], fill=(255, 255, 255, rng.randint(70, 180)))
def sparkle(cx, cy, r):
    poly([(cx, cy - r), (cx + r * .24, cy - r * .24), (cx + r, cy), (cx + r * .24, cy + r * .24),
          (cx, cy + r), (cx - r * .24, cy + r * .24), (cx - r, cy), (cx - r * .24, cy - r * .24)],
         fill=(255, 210, 110, 235))
for sx, sy, sr in [(214, 250, 26), (826, 300, 30), (770, 150, 20), (262, 120, 18), (880, 540, 18)]:
    sparkle(sx, sy, sr)
# warm vignette
vig = Image.new("RGBA", (W, W), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.ellipse([-260 * S, -200 * S, 1284 * S, 1224 * S], outline=(120, 66, 30, 120), width=190 * S)
img.paste(Image.alpha_composite(img.convert("RGBA"),
          vig.filter(ImageFilter.GaussianBlur(90 * S))).convert("RGB"), (0, 0))

out = img.resize((1024, 1024), Image.LANCZOS)
try:
    os.makedirs("/output", exist_ok=True)
    out.save("/output/entry.png", optimize=True)
except OSError:
    out.save("entry.png", optimize=True)
print("wrote entry.png 1024x1024")
