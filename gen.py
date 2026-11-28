#!/usr/bin/env python3
"""Draw a newspaper-style front page summing up world news of
Saturday 28 November 2026. Output: entry.png (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (26, 42, 74)
GOLD = (232, 193, 90)
RED = (178, 34, 34)
CARD = (255, 255, 255)
GREY = (90, 90, 90)
LINE = (180, 175, 165)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_REG = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text):
    draw.text((x, y), text, font=F_BOLD(14), fill=RED)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((W // 2, 16), "THE WORLD IN ONE DAY", font=F_SERIF(52),
       fill=(255, 255, 255), anchor="ma")
d.text((W // 2, 76), "SATURDAY  28  NOVEMBER  2026", font=F_BOLD(30),
       fill=GOLD, anchor="ma")
d.line([24, 118, W - 24, 118], fill=GOLD, width=3)

# ---------- hero: Riyadh missile intercept ----------
hx, hy, hw, hh = 24, 134, 976, 268
d.rectangle([hx, hy, hx + hw, hy + hh], fill=CARD, outline=LINE, width=2)
d.rectangle([hx, hy, hx + hw, hy + 6], fill=RED)
kicker(d, hx + 24, hy + 22, "MIDDLE EAST  ·  SAUDI ARABIA")
para(d, hx + 24, hy + 48, "Missile aimed at Riyadh intercepted",
     F_BOLD(38), 560, 44)
para(d, hx + 24, hy + 150,
     "Saudi air defences shot down a Houthi cruise missile aimed at "
     "Riyadh overnight \u2014 the third weapon type fired at the kingdom "
     "in 72 hours, the Saudi-led coalition said.",
     F_REG(19), 560, 25)

# hero illustration: night sky, skyline, interceptor burst
ix, iy, iw, ih = 640, hy + 16, 336, 236
d.rectangle([ix, iy, ix + iw, iy + ih], fill=(18, 30, 58))
for sx, sy in [(660, 160), (700, 150), (760, 165), (830, 148), (900, 158),
               (950, 170), (690, 185), (860, 180)]:
    d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
# skyline
for bx, bw, bh in [(648, 40, 90), (692, 30, 130), (726, 46, 70),
                   (776, 34, 150), (814, 44, 95), (862, 30, 120),
                   (896, 48, 80), (948, 24, 110)]:
    d.rectangle([bx, iy + ih - bh, bx + bw, iy + ih], fill=(8, 14, 30))
# tower spire
d.polygon([(790, iy + ih - 150), (786, iy + ih - 190), (794, iy + ih - 190)],
          fill=(8, 14, 30))
# interceptor arc
d.arc([700, iy + 10, 940, iy + 170], start=200, end=340, fill=GOLD, width=4)
# burst
cx, cy = 880, iy + 60
for ang in range(0, 360, 30):
    import math
    x2 = cx + 26 * math.cos(math.radians(ang))
    y2 = cy + 26 * math.sin(math.radians(ang))
    d.line([cx, cy, x2, y2], fill=(255, 200, 60), width=3)
d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 220, 100))
d.text((ix + 10, iy + ih - 24), "Riyadh skyline", font=F_REG(13),
       fill=(200, 200, 200))

# ---------- six story panels ----------
stories = [
    ("UKRAINE  ·  WAR", "Russia says it downed 1,246 drones",
     "Moscow claimed a record overnight shoot-down, including 400+ "
     "headed for the capital. Kyiv proposed a Black Sea ceasefire "
     "to let food exports flow.", "drone"),
    ("TAIWAN  ·  ELECTIONS", "Taiwan votes as China sends warplanes",
     "Voters chose mayors across 22 cities and counties and voted "
     "on reversing the nuclear-free energy policy, as China sent "
     "33 warplanes around the island.", "ballot"),
    ("AFGHANISTAN  ·  KUNAR", "Blast beside school kills at least 7",
     "An explosion at a mining-explosives depot next to a school in "
     "Asadabad killed at least 7 pupils and hurt about 100 people, "
     "officials said.", "blast"),
    ("MYANMAR  ·  CONFLICT", "Airstrike on school kills at least 30",
     "A military airstrike hit a school in a rebel-held village in "
     "Magway region, killing at least 30 people, including children, "
     "witnesses said.", "school"),
    ("AUSTRALIA  ·  VICTORIA", "Conservatives sweep Victoria election",
     "The Liberal-National coalition won a landslide in the state "
     "election, ending 12 years of Labor government. Jess Wilson "
     "is set to become premier.", "flag"),
    ("KENYA  ·  JUSTICE", "Cult leader guilty of 123 deaths",
     "A Mombasa court found doomsday pastor Paul Mackenzie guilty "
     "of the manslaughter of 123 followers he told to fast to "
     "death in Shakahola forest.", "gavel"),
]

PW, PH, GX, GY = 312, 186, 16, 16
for i, (kick, head, summ, icon) in enumerate(stories):
    col, row = i % 3, i // 3
    x = 24 + col * (PW + GX)
    y = 418 + row * (PH + GY)
    d.rectangle([x, y, x + PW, y + PH], fill=CARD, outline=LINE, width=2)
    d.rectangle([x, y, x + PW, y + 5], fill=NAVY)
    kicker(d, x + 14, y + 14, kick)
    para(d, x + 14, y + 36, head, F_BOLD(21), PW - 28, 25)
    para(d, x + 14, y + 36 + 25 * len(wrap(d, head, F_BOLD(21), PW - 28)) + 6,
         summ, F_REG(15), PW - 28, 20, fill=(60, 60, 60))

    # small icon, top-right corner beside the kicker (40x28 box)
    ix0, iy0 = x + PW - 52, y + 8
    if icon == "drone":
        d.ellipse([ix0, iy0, ix0 + 10, iy0 + 10], outline=NAVY, width=2)
        d.ellipse([ix0 + 30, iy0, ix0 + 40, iy0 + 10], outline=NAVY, width=2)
        d.rectangle([ix0 + 8, iy0 + 12, ix0 + 32, iy0 + 22], fill=NAVY)
        d.ellipse([ix0 + 8, iy0 + 22, ix0 + 32, iy0 + 27], fill=NAVY)
    elif icon == "ballot":
        d.rectangle([ix0 + 2, iy0 + 6, ix0 + 38, iy0 + 28], outline=NAVY,
                    width=3)
        d.line([ix0 + 6, iy0 + 14, ix0 + 16, iy0 + 4, ix0 + 34, iy0 + 10],
               fill=RED, width=3)
        d.line([ix0 + 8, iy0 + 20, ix0 + 32, iy0 + 20], fill=NAVY, width=2)
    elif icon == "blast":
        import math
        cx, cy = ix0 + 20, iy0 + 14
        pts = []
        for a in range(0, 360, 30):
            r = 14 if (a // 30) % 2 == 0 else 7
            pts.append((cx + r * math.cos(math.radians(a)),
                        cy + r * math.sin(math.radians(a))))
        d.polygon(pts, fill=(255, 180, 40), outline=RED)
    elif icon == "school":
        d.polygon([(ix0, iy0 + 12), (ix0 + 20, iy0), (ix0 + 40, iy0 + 12)],
                  fill=NAVY)
        d.rectangle([ix0 + 4, iy0 + 12, ix0 + 36, iy0 + 26], outline=NAVY,
                    width=3)
        d.rectangle([ix0 + 16, iy0 + 18, ix0 + 24, iy0 + 26], fill=NAVY)
    elif icon == "flag":
        d.line([ix0 + 6, iy0, ix0 + 6, iy0 + 28], fill=NAVY, width=3)
        d.polygon([(ix0 + 6, iy0), (ix0 + 38, iy0 + 6), (ix0 + 6, iy0 + 13)],
                  fill=RED)
    elif icon == "gavel":
        d.rectangle([ix0, iy0 + 4, ix0 + 26, iy0 + 12], fill=NAVY)
        d.line([ix0 + 20, iy0 + 12, ix0 + 32, iy0 + 26], fill=NAVY, width=4)
        d.rectangle([ix0 + 2, iy0 + 24, ix0 + 38, iy0 + 28], fill=NAVY)

# ---------- also today strip ----------
ay = 810
d.rectangle([24, ay, 1000, ay + 118], fill=(235, 230, 218), outline=LINE,
            width=2)
d.text((40, ay + 10), "ALSO TODAY", font=F_BOLD(16), fill=RED)
also = [
    ("SPORT", "Palmeiras beat Estudiantes 1-0 to win a fourth "
     "Copa Libertadores title in Lima."),
    ("CYBER", "College Board says hackers breached SAT and "
     "financial-aid account systems."),
    ("EUROPE", "Germany passed a record \u20ac556bn budget for 2027, "
     "with \u20ac210bn in new borrowing."),
]
for j, (kick, txt) in enumerate(also):
    ax = 40 + j * 320
    d.text((ax, ay + 38), kick, font=F_BOLD(14), fill=NAVY)
    para(d, ax, ay + 58, txt, F_REG(15), 292, 19)

# ---------- footer ----------
d.line([24, 946, 1000, 946], fill=LINE, width=2)
d.text((W // 2, 958), "Sources: Reuters, AP, RFE/RL  ·  All events of "
       "28 November 2026", font=F_REG(15), fill=GREY, anchor="ma")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), "bytes")
