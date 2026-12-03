"""Christmas scenes indoors: the workshop, the table, the fireside and the stage."""

import math

from ...utils.canvas import scale
from ...utils.draw import TAU, add, clamp, disc, ease, ellipse, glow, hline, line, mix, rect, seg, tri, vgradient
from ...utils.noise import rand
from .common import NOTE
from .gfx import PAL, SKIN, bigperson, cos, edge_fade, person, pine, sin, snow, sprite, tiny

# ---------------------------------------------------------------- toy factory
TOYS = (
    ["BB...BB", "BBBBBBB", ".BKBKB.", ".BBTBB.", "..BBB..", "BBRRRBB", ".BBTBB.", ".BB.BB."],
    [".......", ".......", "..UUU..", ".UCUCU.", "RRRRRRR", "RRYRRRR", "KK...KK", "KK...KK"],
    ["...Y...", ".MMMMM.", ".MCMCM.", ".MMMMM.", "MGGGGGM", "MGRGYGM", ".GGGGG.", ".M...M."],
    [".......", "..RRR..", ".RRWRR.", "UUUUUUU", "YYYYYYY", "UUUUUUU", ".GGGGG.", "..GGG.."],
)


GREY_PAL = {k: ((45, 45, 55) if k == "K" else (100, 100, 112)) for k in PAL}


ELF = [
    "...G...",
    "..GGG..",
    ".GGGGG.",
    "RRRRRRR",
    "SSSSSSS",
    ".SKSKS.",
    ".SSSSS.",
    "..RRR..",
    ".GGGGG.",
    ".GGYGG.",
    ".GGGGG.",
    ".GGGGG.",
    ".GGGGG.",
]


def gear(c, cx, cy, r, ang, col, teeth=8):
    disc(c, cx, cy, r, col)
    for k in range(teeth):
        a = ang + TAU * k / teeth
        x, y = cx + (r + 1.2) * cos(a), cy + (r + 1.2) * sin(a)
        rect(c, int(round(x - 0.5)), int(round(y - 0.5)), int(round(x + 0.5)), int(round(y + 0.5)), col)
    disc(c, cx, cy, max(1, r // 3), (30, 26, 40))
    c.put(int(round(cx + r * 0.6 * cos(ang))), int(round(cy + r * 0.6 * sin(ang))), scale(col, 0.5))


def toy_factory(c, t):
    L = 8.0
    tt = t % L
    p = tt / L
    vgradient(c, (26, 18, 40), (16, 12, 28))
    for x in range(0, 64, 16):
        rect(c, x, 0, x, 49, (20, 14, 32))
    gear(c, 55, 21, 6, TAU * p, (200, 150, 40))
    gear(c, 44, 26, 4, -TAU * p * 1.5 + 0.3, (160, 160, 175), 6)
    rect(c, 30, 2, 48, 10, (120, 20, 30))
    rect(c, 31, 3, 47, 9, (50, 10, 20))
    tiny(c, "TOYS", 32, 4, (255, 210, 80))
    for i in range(0, 18, 3):
        if int(tt * 4 + i) % 3:
            c.put(30 + i, 2, (255, 240, 150))
            c.put(31 + i, 10, (255, 240, 150))
    s = tt / 2.0
    k = int(s)
    f = s - k
    move = ease(seg(f, 0, 0.45))
    down = sin(math.pi * seg(f, 0.52, 0.9))
    # elves behind the belt
    sprite(c, ELF, 9, 36 + (1 if 0.5 < f < 0.6 else 0), PAL)
    ha = 0.3 - 1.9 * abs(sin(math.pi * seg(f, 0.45, 1.0) * 2)) if f > 0.45 else 0.3
    hx, hy = 9 - 5 * cos(ha), 45 + 5 * sin(ha)
    line(c, 9, 45, hx, hy, (150, 100, 50))
    rect(c, int(hx) - 1, int(hy) - 1, int(hx), int(hy) + 1, (190, 190, 205))
    sprite(c, ELF, 42, 36, dict(PAL, G=(200, 40, 40), R=(30, 150, 60)), True)
    rect(c, 47, 44, 50, 48, (225, 220, 200))
    hline(c, 48, 49, 45, (90, 90, 100))
    hline(c, 48, 49, 47, (90, 90, 100))
    # the press
    py = 20 + int(down * 13)
    rect(c, 20, 0, 23, py, (90, 90, 105))
    rect(c, 21, 0, 21, py, (140, 140, 155))
    rect(c, 15, py, 28, py + 3, (170, 60, 50))
    hline(c, 15, 28, py + 3, (230, 190, 60))
    # belt
    rect(c, 0, 49, 63, 52, (62, 62, 76))
    hline(c, 0, 63, 49, (110, 110, 128))
    off = int((k + move) * 16)
    for x in range(-4 + (off % 4), 64, 4):
        rect(c, x, 50, x, 51, (30, 30, 40))
    for x in (4, 22, 40, 58):
        disc(c, x, 56, 2, (90, 90, 105))
        c.put(x + int(round(1.4 * cos(off * 0.5))), 56 + int(round(1.4 * sin(off * 0.5))), (30, 30, 40))
        rect(c, x, 59, x, 63, (50, 50, 62))
    for m in range(-1, 5):
        x = int(-14 + 16 * m + move * 16)
        painted = m >= 2 or (m == 1 and f > 0.72)
        sprite(c, TOYS[(m - k) % 4], x, 41, PAL if painted else GREY_PAL)
    if 0.68 < f < 0.82:
        q = (f - 0.68) / 0.14
        for i in range(8):
            a = i * 0.8
            c.put(int(21 + cos(a) * (6 + q * 6)), int(42 + sin(a) * (3 + q * 4)), (255, 240, 140))
    if f > 0.5 and int(f * 12) % 2 == 0:
        tiny(c, "!", 3, 33, (255, 230, 120))
    if f > 0.6:  # the inspector's tick
        line(c, 51, 35, 53, 37, (80, 255, 120))
        line(c, 53, 37, 57, 32, (80, 255, 120))


# ---------------------------------------------------------------- decorating the tree
BAUBLES = ((26, 44, "R"), (37, 46, "Y"), (31, 37, "U"), (24, 50, "C"), (36, 32, "R"), (40, 51, "P"), (29, 28, "Y"),
           (32, 49, "V"), (34, 22, "C"), (30, 18, "R"))  # fmt: skip


def decorate(c, t):
    L = 14.0
    tt = (t + 3.0) % L
    p = tt / L
    vgradient(c, (34, 14, 26), (22, 10, 20))
    rect(c, 2, 8, 14, 24, (60, 40, 30))
    rect(c, 3, 9, 13, 23, (6, 10, 34))
    rect(c, 8, 9, 8, 23, (60, 40, 30))
    hline(c, 3, 13, 16, (60, 40, 30))
    snow(c, p, 40, "dw", ymax=24)
    rect(c, 0, 0, 2, 26, (34, 14, 26))
    rect(c, 14, 0, 63, 7, (34, 14, 26))
    rect(c, 15, 8, 63, 24, (34 - 2, 14, 25))
    for y in range(8, 24):
        mixc = mix((34, 14, 26), (22, 10, 20), y / 63)
        rect(c, 15, y, 63, y, mixc)
    rect(c, 0, 58, 63, 63, (70, 42, 24))
    hline(c, 0, 63, 58, (100, 62, 34))
    lit = tt > 11.2
    pine(c, 32, 55, 42, (14, 105, 50) if not lit else (18, 125, 58), (8, 70, 36), hw=15, tiers=4)
    rect(c, 28, 55, 36, 58, (170, 40, 40))
    hline(c, 28, 36, 55, (220, 180, 60))
    # garland
    g = seg(tt, 8.2, 9.6)
    for i in range(int(g * 30)):
        u = i / 30
        for row, (ya, w) in enumerate(((24, 6), (36, 10), (47, 14))):
            x = 32 + (u * 2 - 1) * w * (1 if row % 2 else -1)
            c.put(int(x), int(ya + 3 * sin(u * math.pi) + (u * 2 - 1) * 2), (230, 190, 60))
    n = int(clamp(tt / 0.8, 0, 10))
    for i, (bx, by, ch) in enumerate(BAUBLES[:n]):
        col = PAL[ch]
        rect(c, bx, by, bx + 1, by + 1, col)
        c.put(bx, by, mix(col, (255, 255, 255), 0.6))
        if lit:
            glow(c, bx, by, 3, col, 0.5 + 0.4 * sin(TAU * (tt * 1.5 + i * 0.37)))
        elif i == n - 1 and tt / 0.8 - n < 0.5:
            for a in range(4):
                c.put(bx + (2, 0, -2, 0)[a], by + (0, 2, 0, -2)[a], (255, 255, 220))
    if lit:
        for i in range(26):
            u = rand("ld", i, 1)
            y = 16 + int(u * 36)
            w = 2 + (y - 14) * 0.3
            x = 32 + int((rand("ld", i, 2) * 2 - 1) * w)
            if rand("ld", i, int(tt * 4)) < 0.6:
                c.put(x, y, PAL["RYUCPO"[i % 6]])
    # the star
    sy = None
    if tt > 9.6:
        sy = 22 - 12 * ease(seg(tt, 9.8, 10.8))
        if tt > 10.8:
            sy = 10
        sx = 40 - 8 * ease(seg(tt, 9.8, 10.8))
        col = (255, 215, 70)
        rect(c, int(sx) - 1, int(sy) - 1, int(sx) + 1, int(sy) + 1, col)
        for dx, dy in ((0, -2), (0, 2), (-2, 0), (2, 0)):
            c.put(int(sx) + dx, int(sy) + dy, col)
        if lit:
            glow(c, sx, sy, 7, (255, 200, 60), 0.6 + 0.3 * sin(TAU * tt))
            for dx, dy in ((0, -3), (0, 3), (-3, 0), (3, 0), (2, 2), (-2, -2), (2, -2), (-2, 2)):
                if int(tt * 6 + dx + dy) % 2:
                    c.put(int(sx) + dx, int(sy) + dy, (255, 240, 170))
    # the ladder and the grown-up on it
    line(c, 45, 57, 41, 24, (150, 110, 60))
    line(c, 50, 57, 46, 24, (150, 110, 60))
    for i in range(5):
        hline(c, 45 - i // 2 * 1 - (1 if i > 2 else 0), 49 - i // 2 - (1 if i > 2 else 0), 53 - i * 6, (150, 110, 60))
    reach = tt < 8 and int(tt / 0.8) % 2 == 1 and (tt / 0.8) % 1 > 0.5
    top = person(c, 46, 35, (60, 90, 200), None, arms=0 if tt > 11.2 else 2, face=-1, legs=(60, 50, 40))
    if 9.6 < tt <= 10.8:
        line(c, 43, top + 1, 41 - 8 * ease(seg(tt, 9.8, 10.8)) + 2, (sy or 22) + 2, scale((60, 90, 200), 0.75))
    elif reach:
        c.put(42, top + 1, SKIN)
    # the child fetching baubles from the box
    rect(c, 2, 52, 10, 57, (150, 100, 50))
    hline(c, 2, 10, 52, (190, 140, 70))
    for i, ch in enumerate("RYU"):
        c.put(4 + i * 2, 51, PAL[ch])
    if tt < 8:
        q = (tt / 1.6) % 1
        go = q < 0.5
        kx = 12 + 9 * (ease(q * 2) if go else 1 - ease(q * 2 - 1))
        top = person(c, kx, 57, (230, 150, 40), (200, 40, 60), small=True, step=tt * 4, arms=3 if go else 0,
                     face=1 if go else -1, bobble=(240, 240, 240))  # fmt: skip
        if go:
            c.put(int(kx) + 3, top - 3, PAL["RYUCP"[int(tt / 1.6) % 5]])
    else:
        j = int(abs(sin(TAU * tt)) * 3) if lit else 0
        person(c, 14, 57 - j, (230, 150, 40), (200, 40, 60), small=True, arms=1 if lit else 0, bobble=(240, 240, 240))
    edge_fade(c, tt, L, 0.5)


def fire(c, x0, x1, base, h, tt, k=1.0):
    for x in range(x0, x1 + 1):
        edge = min(x - x0, x1 - x) / max(1.0, (x1 - x0) / 2.0)
        n = 0.5 + 0.25 * sin(x * 1.3 + TAU * tt * 2) + 0.25 * sin(x * 0.7 - TAU * tt * 3 + 1)
        hh = int(h * k * (0.35 + 0.65 * edge) * (0.45 + 0.55 * n))
        for j in range(hh):
            u = j / max(1, hh)
            col = (255, 240, 150) if u < 0.25 else (255, 170, 30) if u < 0.6 else (220, 60, 20)
            c.put(x, base - j, col)


# ---------------------------------------------------------------- pulling crackers
def crackers(c, t):
    L = 10.0
    tt = (t + 0.9) % L
    p = tt / L
    vgradient(c, (16, 40, 32), (10, 24, 22))
    for x in range(0, 64, 8):  # holly garland
        for dx, dy in ((0, 3), (1, 4), (2, 5), (3, 5), (4, 5), (5, 4), (6, 3), (7, 2)):
            c.put(x + dx, dy, (20, 130, 60))
            c.put(x + dx, dy - 1, (12, 90, 44))
        c.put(x + 3, 6, (230, 30, 40))
        c.put(x + 4, 7, (230, 30, 40))
    rect(c, 26, 12, 38, 22, (120, 85, 40))
    rect(c, 27, 13, 37, 21, (20, 30, 60))
    tri(c, 32, 15, 5, 3, (20, 130, 60))
    c.put(32, 14, (255, 220, 80))
    bang = 4.5
    pulled = tt >= bang
    strain = seg(tt, 2.0, bang) if not pulled else 0
    lean = int(round(strain * 2)) if not pulled else (3 if tt < bang + 0.6 else 0)
    laugh = pulled and tt < 9
    rise = ease(seg(tt, 0.3, 1.5))
    lower = ease(seg(tt, 8.4, 9.4))
    hy = 44 - 15 * rise + 16 * lower
    shake = int(round(sin(tt * 40) * strain)) if not pulled else 0
    gap = 0 if not pulled else 4
    looks = ((9, (60, 90, 190), (240, 200, 60), -1), (54, (190, 50, 110), (80, 220, 240), 1))
    for x, coat, crown, d in looks:
        X = x + d * lean
        bob = 1 if laugh and int(tt * 5) % 2 else 0
        cy = bigperson(c, X, 49 - bob, coat, arms=2, mouth=laugh or strain > 0.5, scarf=None)
        if pulled:
            drop = min(0, -10 + int((tt - bang) * 30))
            rect(c, X - 3, cy - 5 + drop, X + 3, cy - 4 + drop, crown)
            for k in (-3, -1, 1, 3):
                c.put(X + k, cy - 6 + drop, crown)
        else:
            rect(c, X - 3, cy - 4, X + 3, cy - 3, (90, 60, 40) if d < 0 else (230, 190, 90))
        hx = 32 + d * (10 + gap + lean) + shake
        line(c, X - d * 4, cy + 6, hx, int(hy) + 1, scale(coat, 0.7))
        line(c, X - d * 4, cy + 7, hx, int(hy) + 2, scale(coat, 0.7))
        rect(c, hx - 1, int(hy), hx, int(hy) + 2, SKIN)
    # the cracker
    Y = int(hy)
    for d in (-1, 1):
        off = d * (gap + lean) + shake
        for i in range(10):
            x = 32 + d * i + off - (1 if d > 0 else 0) + (1 if d > 0 else 0)
            hh = 2 if i < 5 else 1 if i < 7 else 2
            col = (210, 30, 45) if i < 5 else (255, 210, 70) if i < 7 else (30, 150, 70)
            if i in (1, 3):
                col = (255, 210, 70)
            rect(c, x, Y - hh + 1, x, Y + hh, col)
    if pulled and tt < bang + 2.8:
        q = tt - bang
        if q < 0.35:
            glow(c, 32, Y, 14, (255, 240, 180), 1.2 * (1 - q / 0.35))
            for i in range(8):
                a = i * TAU / 8
                line(
                    c,
                    32 + cos(a) * 3,
                    Y + sin(a) * 3,
                    32 + cos(a) * (5 + q * 20),
                    Y + sin(a) * (5 + q * 20),
                    (255, 245, 170),
                )
        if q < 0.9:
            tiny(c, "BANG!", 32, 8 - int(q * 3), (255, 235, 120), "center")
        for i in range(22):
            a = rand("cf", i, 1) * TAU
            v = 10 + rand("cf", i, 2) * 22
            x = 32 + cos(a) * v * q * (1 - q * 0.15)
            y = Y + sin(a) * v * q * 0.7 - 6 * q + 7 * q * q
            if y < 43:
                c.put(int(x), int(y), PAL["RYGCPVO"[i % 7]])
    # the table
    rect(c, 3, 44, 60, 63, (150, 26, 38))
    hline(c, 3, 60, 44, (255, 210, 90))
    for x in range(3, 61):
        c.put(x, 62 + ((x // 2) % 2), (255, 210, 90))
    rect(c, 0, 62, 2, 63, (10, 24, 22))
    # the bird, steaming, and candles
    ellipse(c, 32, 44, 11, 1.5, (150, 150, 168))
    ellipse(c, 32, 39, 8, 4.5, (200, 115, 40))
    ellipse(c, 30, 37, 4, 2, (235, 150, 60))
    for d in (-1, 1):
        ellipse(c, 32 + d * 8, 41, 2.5, 2, (170, 90, 30))
        c.put(32 + d * 11, 39, (235, 235, 225))
        c.put(32 + d * 12, 38, (235, 235, 225))
    for i in range(3):
        f = (p * 5 + i / 3) % 1
        c.put(int(29 + i * 3 + sin(f * 6 + i) * 1.5), int(33 - f * 7), scale((150, 150, 165), 1 - f))
    for x in (20, 44):
        rect(c, x - 1, 42, x + 1, 43, (255, 210, 90))
        rect(c, x, 36, x, 41, (235, 230, 210))
        fl = int(tt * 7 + x) % 2
        c.put(x, 35, (255, 190, 50))
        c.put(x + (fl - 0) * 0, 34 - fl, (255, 240, 160))
        glow(c, x, 34, 6, (255, 180, 60), 0.4 + 0.1 * fl)
    for x in (14, 50):
        rect(c, x - 1, 39, x + 1, 41, (150, 30, 60))
        c.put(x, 42, (200, 200, 215))
        rect(c, x - 1, 43, x + 1, 43, (200, 200, 215))
    edge_fade(c, tt, L, 0.45)


# ---------------------------------------------------------------- stockings by the fire
def stockings(c, t):
    L = 12.0
    tt = (t + 1.0) % L
    p = tt / L
    vgradient(c, (30, 18, 34), (20, 12, 24))
    # surround and mantel
    rect(c, 8, 24, 55, 57, (120, 50, 36))
    for y in range(24, 58, 4):
        hline(c, 8, 55, y, (80, 32, 26))
        for x in range(8 + (y // 4 % 2) * 4, 56, 8):
            rect(c, x, y, x, y + 3, (80, 32, 26))
    rect(c, 18, 32, 45, 57, (14, 8, 10))
    rect(c, 5, 19, 58, 23, (150, 100, 55))
    hline(c, 5, 58, 19, (200, 145, 80))
    rect(c, 0, 58, 63, 63, (70, 40, 26))
    ellipse(c, 32, 60, 22, 2.5, (110, 30, 50))
    # fire
    glow(c, 32, 50, 22, (255, 120, 30), 0.35 + 0.08 * sin(TAU * tt * 3))
    rect(c, 22, 55, 42, 56, (70, 40, 22))
    line(c, 24, 55, 39, 52, (90, 52, 28))
    fire(c, 22, 42, 54, 16, tt)
    for i in range(5):
        f = (p * 6 + i / 5) % 1
        c.put(int(26 + i * 3 + sin(f * 9 + i) * 2), int(44 - f * 11), scale((255, 200, 80), 1 - f))
    # mantel: candle, clock, garland
    for x in range(6, 58, 2):
        c.put(x, 18 - (x // 2) % 2, (20, 120, 55))
    for x in range(9, 58, 8):
        c.put(x, 18, (230, 40, 40))
    rect(c, 28, 9, 36, 17, (110, 70, 36))
    disc(c, 32, 13, 3, (235, 225, 190))
    line(c, 32, 13, 32, 11, (20, 20, 20))
    c.put(33, 13, (20, 20, 20))
    c.put(32, 18 + 0, (255, 210, 80))
    for x in (12, 51):
        rect(c, x, 12, x, 17, (230, 225, 205))
        c.put(x, 11 - int(tt * 6 + x) % 2, (255, 200, 60))
        glow(c, x, 11, 5, (255, 180, 60), 0.4)
    # stockings fill one at a time
    looks = ((14, (210, 35, 45), 3.0), (30, (35, 150, 75), 5.2), (46, (70, 110, 220), 7.4))
    for i, (x, col, when) in enumerate(looks):
        full = tt >= when
        sw = int(round(sin(TAU * p * 3 + i * 2) * 0.6))
        pop = seg(tt, when, when + 0.4)
        if full:
            h = int(4 * pop)
            if i == 0:  # a teddy
                rect(c, x + 1, 26 - h, x + 4, 26, (160, 105, 55))
                c.put(x + 1, 25 - h, (160, 105, 55))
                c.put(x + 4, 25 - h, (160, 105, 55))
                c.put(x + 2, 27 - h, (20, 15, 15))
            elif i == 1:  # a candy cane
                rect(c, x + 2, 26 - h, x + 2, 26, (235, 235, 235))
                c.put(x + 3, 25 - h, (220, 40, 40))
                c.put(x + 4, 26 - h, (235, 235, 235))
                c.put(x + 2, 28 - h, (220, 40, 40))
                c.put(x + 2, 26 - h, (220, 40, 40))
            else:  # a parcel
                rect(c, x + 1, 26 - h, x + 4, 26, (250, 200, 60))
                rect(c, x + 2, 26 - h, x + 2, 26, (220, 40, 40))
        rect(c, x + sw, 24, x + 5 + sw, 26, (235, 235, 240))
        w = 1 if full else 0
        rect(c, x + sw - w, 27, x + 5 + sw, 33, col)
        rect(c, x + sw - w, 34, x + 8 + sw, 37, col)
        rect(c, x + 7 + sw, 35, x + 8 + sw, 37, (235, 235, 240))
        if i == 1:
            hline(c, x + sw, x + 5 + sw, 29, (235, 235, 240))
            hline(c, x + sw, x + 5 + sw, 32, (235, 235, 240))
        if when - 1.2 < tt < when + 0.8:  # the sparkle that brings the present
            q = seg(tt, when - 1.2, when)
            mx, my = 32 + (x + 3 - 32) * q, 30 - 22 * sin(math.pi * q) * 0.6 - 8 * q + 2
            for k in range(7):
                a = k * 0.9 + tt * 9
                rr = (k % 3) + (4 * seg(tt, when, when + 0.8))
                c.put(int(mx + cos(a) * rr), int(my + sin(a) * rr), (255, 240, 150) if k % 2 else (255, 255, 255))
    # the cat on the rug
    br = int(round(sin(TAU * p * 6) * 0.6))
    awake = tt > 7.6
    ellipse(c, 14, 57 - br * 0.5, 6, 3 + br * 0.5, (205, 125, 50))
    disc(c, 8, 55, 2.5, (205, 125, 50))
    c.put(6, 52 - (1 if awake else 0), (205, 125, 50))
    c.put(10, 52 - (1 if awake else 0), (205, 125, 50))
    if awake:
        c.put(7, 55, (120, 230, 120))
        c.put(9, 55, (120, 230, 120))
    tw = sin(TAU * p * (12 if awake else 3))
    line(c, 20, 58, 23, 58 - int(1.5 + 1.5 * tw), (205, 125, 50))
    edge_fade(c, tt, L, 0.45)


# ---------------------------------------------------------------- the train round the tree
ENGINE = [
    "..........KK..",
    ".GGGGGG...KK..",
    ".GCCCCG..KKKK.",
    ".GCCCCG...RR.Y",
    ".GGGGGGRRRRRR.",
    ".GGGGGGRRRRRRR",
    ".GGYYGGRRYYRRR",
    "KKKKKKKKKKKKKK",
]


def train(c, t):
    L = 12.0
    tt = t % L
    p = tt / L
    vgradient(c, (26, 12, 30), (16, 8, 20))
    rect(c, 0, 50, 63, 63, (60, 34, 24))
    ellipse(c, 32, 55, 31, 7, (110, 24, 36))
    # back straight of the track, and the little train on it
    # tree and presents
    pine(c, 32, 50, 50, (16, 115, 55), (8, 76, 38), hw=20, tiers=4)
    for i in range(16):
        y = 6 + int(rand("tl", i, 1) * 38)
        x = 32 + int((rand("tl", i, 2) * 2 - 1) * (y - 2) * 0.36)
        col = PAL["RYCPO"[i % 5]]
        on = rand("tl", i, int(tt * 2)) < 0.7
        c.put(x, y, col if on else scale(col, 0.3))
        if on:
            add(c, x + 1, y, col, 0.3)
            add(c, x, y + 1, col, 0.3)
    rect(c, 31, 1, 33, 3, (255, 215, 80))
    c.put(32, 0, (255, 215, 80))
    c.put(30, 2, (255, 215, 80))
    c.put(34, 2, (255, 215, 80))
    glow(c, 32, 2, 6, (255, 200, 60), 0.4 + 0.2 * sin(TAU * p * 6))
    hline(c, 4, 59, 47, (90, 90, 100))
    if tt >= 6:
        q = (tt - 6) / 6.0
        x = int(66 - q * 96)
        for k, col in enumerate(("R", "U", "Y", "G")):
            wx = x + 3 + k * 6
            rect(c, wx, 44 if k else 43, wx + 4, 46, PAL[col] if k else (220, 40, 40))
            if k == 0:
                rect(c, wx + 3, 42, wx + 4, 43, PAL["G"])
                c.put(wx + 1, 42, (20, 20, 24))
            c.put(wx + 1, 47, (20, 20, 24))
            c.put(wx + 3, 47, (20, 20, 24))
        for i in range(3):
            f = (tt * 2 + i / 3) % 1
            c.put(int(x + 4 + f * 5), int(41 - f * 5), scale((170, 170, 185), 1 - f))
    for x, w, h, col, rb in ((8, 9, 7, "U", "Y"), (18, 6, 5, "R", "W"), (41, 7, 6, "V", "Y"), (49, 9, 8, "G", "R")):
        rect(c, x, 53 - h, x + w - 1, 52, PAL[col])
        rect(c, x + w // 2, 53 - h, x + w // 2, 52, PAL[rb])
        hline(c, x, x + w - 1, 53 - h + h // 2, PAL[rb])
    # the front straight
    hline(c, 0, 63, 61, (130, 130, 145))
    for x in range(1, 64, 4):
        rect(c, x, 62, x + 1, 62, (90, 60, 36))
    if tt < 6.5:
        q = tt / 6.0
        x = int(-46 + q * 112)
        bobs = int(tt * 8) % 2
        for k, (col, load) in enumerate((("U", "Y"), ("Y", "R"))):
            wx = x + 1 + k * 15
            rect(c, wx, 54, wx + 11, 58, PAL[col])
            hline(c, wx, wx + 11, 54, scale(PAL[col], 0.6))
            rect(c, wx + 2, 50, wx + 5, 53, PAL[load])
            rect(c, wx + 3, 50, wx + 3, 53, (240, 240, 240))
            rect(c, wx + 7, 51 + (k % 2), wx + 9, 53, PAL["PG"[k]])
            hline(c, wx + 12, wx + 14, 57, (60, 60, 70))
            for dx in (2, 9):
                disc(c, wx + dx, 59, 1.5, (30, 30, 36))
                c.put(wx + dx + (bobs), 59 + (1 - bobs) - 0, (150, 150, 160))
        ex = x + 31
        sprite(c, ENGINE, ex, 51)
        for dx in (2, 7, 11):
            disc(c, ex + dx, 59, 1.5, (30, 30, 36))
            c.put(ex + dx + bobs, 59 + (1 - bobs), (150, 150, 160))
        hline(c, ex + 2, ex + 11, 59 + bobs, (200, 200, 210))
        for i in range(5):
            f = (tt * 1.5 + i / 5) % 1
            disc(c, ex + 10 - f * 12, 49 - f * 12, 1 + f * 1.6, scale((160, 160, 178), 1 - f))


# ---------------------------------------------------------------- advent candles
def candles(c, t):
    L = 12.0
    tt = t % L
    p = tt / L
    vgradient(c, (24, 10, 34), (12, 6, 20))
    rect(c, 22, 2, 41, 20, (70, 46, 30))
    rect(c, 23, 3, 40, 19, (6, 10, 36))
    snow(c, p, 30, "cw", ymax=20)
    rect(c, 0, 0, 21, 21, (24, 10, 33))
    rect(c, 42, 0, 63, 21, (24, 10, 33))
    rect(c, 31, 3, 32, 19, (70, 46, 30))
    hline(c, 23, 40, 11, (70, 46, 30))
    rect(c, 0, 58, 63, 63, (70, 40, 26))
    xs = (10, 24, 38, 52)
    tops = (30, 34, 26, 31)
    blow = seg(tt, 10.3, 11.0)
    out = tt >= 11.0
    # taper position: visits each candle in turn
    lit_at = (1.2, 3.0, 4.8, 6.6)
    for i, x in enumerate(xs):
        top = tops[i]
        rect(c, x - 2, top, x + 2, 50, (205, 30, 40))
        rect(c, x + 1, top, x + 2, 50, (150, 18, 28))
        c.put(x - 2, top + 3, (235, 80, 80))
        c.put(x - 1, top + 5 + i, (235, 80, 80))
        rect(c, x, top - 2, x, top - 1, (40, 30, 30))
        lit = lit_at[i] <= tt and not out
        if lit:
            fl = sin(TAU * tt * 3 + i * 1.7)
            leanx = int(round(blow * 3 + 0.4 * fl))
            grow = seg(tt, lit_at[i], lit_at[i] + 0.4) * (1 - blow * 0.5)
            h = int(2 + 4 * grow + (1 if fl > 0.3 else 0))
            for j in range(h):
                u = j / h
                xx = x + int(round(leanx * u))
                w = 1 if 0.15 < u < 0.6 else 0
                col = (255, 245, 190) if u < 0.4 else (255, 190, 50) if u < 0.75 else (240, 110, 30)
                rect(c, xx - w, top - 3 - j, xx + w, top - 3 - j, col)
            glow(c, x, top - 5, 10, (255, 170, 60), 0.5 + 0.08 * fl)
        elif out:
            for k in range(4):
                f = seg(tt, 11.0, 12.0)
                yy = top - 3 - f * 12 - k * 2
                c.put(int(x + 2 * f * 3 + sin(k + f * 6) * 1.5), int(yy), scale((150, 150, 170), (1 - f) * (1 - k / 5)))
    # the wreath
    for i in range(64):
        y = 51 + int(3 * sin(i * math.pi / 63))
        for j in range(6):
            col = (16, 120, 55) if (i + j) % 3 else (10, 84, 42)
            c.put(i, y + j, col)
        if i % 7 == 3:
            rect(c, i, y + 2, i + 1, y + 3, (225, 35, 45))
        if i % 7 == 6:
            c.put(i, y + 4, (255, 215, 90))
    # the taper
    if tt < 7.4:
        k = 0
        while k < 3 and tt > lit_at[k] + 0.5:
            k += 1
        if k == 0:
            q = ease(seg(tt, 0.0, 1.1))
            tx, ty = 70 - (70 - xs[0] - 1) * q, 10 + (tops[0] - 14) * q
        else:
            q = ease(seg(tt, lit_at[k - 1] + 0.5, lit_at[k] - 0.1))
            tx = xs[k - 1] + 1 + (xs[k] - xs[k - 1]) * q
            ty = tops[k - 1] - 4 + (tops[k] - tops[k - 1]) * q - 5 * sin(math.pi * q)
        if tt > 7.0:
            ty -= (tt - 7.0) * 80
        line(c, tx, ty, tx + 12, ty - 9, (220, 200, 150))
        c.put(int(tx), int(ty) - 1, (255, 200, 60))
        c.put(int(tx), int(ty) - 2, (255, 245, 190))
        glow(c, tx, ty - 1, 4, (255, 180, 60), 0.5)
    if 10.1 < tt < 11.2:  # the draught
        for k in range(5):
            xx = int(-10 + (tt - 10.1) * 90 - k * 5)
            hline(c, xx, xx + 4, 12 + k * 6 + int(sin(tt * 9 + k) * 2), (70, 80, 120))


# ---------------------------------------------------------------- cooking the turkey
def turkey(c, t):
    L = 12.0
    tt = (t + 1.0) % L
    vgradient(c, (20, 36, 46), (12, 22, 30))
    for y in range(0, 22, 6):  # tiles
        hline(c, 0, 63, y, (14, 26, 36))
    for x in range(0, 64, 8):
        rect(c, x, 0, x, 21, (14, 26, 36))
    rect(c, 0, 58, 63, 63, (80, 60, 50))
    for x in range(0, 64, 8):
        rect(c, x + (4 if (x // 8) % 2 else 0), 58, x + (4 if (x // 8) % 2 else 0) + 3, 60, (110, 90, 80))
    # shelf with pans
    rect(c, 2, 9, 20, 10, (120, 80, 44))
    rect(c, 4, 4, 9, 8, (190, 100, 50))
    rect(c, 12, 5, 18, 8, (150, 150, 165))
    hline(c, 18, 21, 5, (150, 150, 165))
    done = tt >= 4.0
    opening = ease(seg(tt, 4.6, 5.6))
    lift = ease(seg(tt, 6.0, 7.6))
    cook = seg(tt, 0, 4.0)
    # the oven
    ox0, ox1, oy0 = 24, 61, 24
    rect(c, ox0, oy0, ox1, 57, (150, 152, 168))
    rect(c, ox0, oy0, ox1, oy0 + 1, (200, 202, 215))
    rect(c, ox0, oy0 + 2, ox1, oy0 + 7, (60, 62, 76))
    for i, x in enumerate((29, 35, 41)):
        disc(c, x, oy0 + 5, 1.5, (210, 210, 220))
        c.put(x, oy0 + 4, (220, 40, 40))
    # timer
    disc(c, 54, oy0 + 5, 2.5, (235, 230, 205))
    a = -math.pi / 2 + TAU * cook
    line(c, 54, oy0 + 5, 54 + 2 * cos(a), oy0 + 5 + 2 * sin(a), (200, 30, 30))
    # cavity
    rect(c, ox0 + 3, 34, ox1 - 3, 54, (26, 12, 10))
    heat = 0.55 + 0.2 * sin(TAU * tt * 2) if not done else 0.5 * (1 - opening)
    glow(c, 42, 50, 18, (255, 110, 20), heat)
    for x in range(ox0 + 4, ox1 - 3, 2):
        c.put(x, 53, (255, int(120 + 80 * sin(x + TAU * tt * 3)), 30) if tt < 4.6 else (90, 30, 20))
    hline(c, ox0 + 3, ox1 - 3, 50, (90, 90, 100))
    raw, gold = (225, 190, 150), (200, 112, 40)
    tcol = mix(raw, gold, cook)
    tx, ty = 42, 44 - 26 * lift

    def bird(x, y):
        y = int(y)
        rect(c, x - 11, y + 5, x + 11, y + 6, (120, 122, 140))
        ellipse(c, x, y, 8, 5, tcol)
        ellipse(c, x - 2, y - 2, 4, 2, mix(tcol, (255, 235, 190), 0.35))
        for d in (-1, 1):
            ellipse(c, x + d * 8, y + 2, 2.5, 2, scale(tcol, 0.82))
            c.put(x + d * 11, y, (240, 238, 225))
            c.put(x + d * 12, y - 1, (240, 238, 225))

    if lift < 0.05:
        bird(tx, ty)
    # door: glass while shut, folded down when open
    if opening < 1:
        dh = int(22 * (1 - opening))
        rect(c, ox0 + 2, 33, ox1 - 2, 33, (120, 122, 138))
        for y in range(34, 34 + dh):
            for x in range(ox0 + 3, ox1 - 2):
                if (x + y) % 9 == 0 or (x + y) % 9 == 1 and y % 2:
                    add(c, x, y, (120, 140, 160), 0.35)
        rect(c, ox0 + 2, 33 + 21 - dh + 0, ox0 + 2, 55, (120, 122, 138))
        rect(c, ox1 - 2, 33 + 21 - dh, ox1 - 2, 55, (120, 122, 138))
        rect(c, ox0 + 6, 31 + int(opening * 22), ox1 - 6, 32 + int(opening * 22), (225, 225, 235))
    else:
        rect(c, ox0 + 1, 55, ox1 - 1, 57, (190, 192, 206))
        rect(c, ox0 + 6, 58, ox1 - 6, 58, (225, 225, 235))
    if lift >= 0.05:
        bird(tx, ty)
    if 4.6 < tt:  # steam
        for i in range(7):
            f = (tt * 0.7 + i / 7) % 1
            bx = tx - 8 + i * 3 + sin(f * 6 + i) * 2
            c.put(int(bx), int(ty - 6 - f * 12), scale((170, 175, 190), (1 - f) * min(1, (tt - 4.6))))
    if 4.0 <= tt < 5.2:
        tiny(c, "DING!", 44, 14 - int((tt - 4) * 3), (255, 230, 120), "center")
        for d in (-1, 1):
            line(c, 54 + d * 4, oy0 + 2, 54 + d * 6, oy0, (255, 230, 120))
    # the cook
    cxp = 11 + 6 * ease(seg(tt, 4.2, 5.0)) - 6 * ease(seg(tt, 7.6, 8.4)) * 0
    happy = tt > 7.6
    jump = int(abs(sin(TAU * (tt - 7.6) * 1.2)) * 3) if 7.6 < tt < 10.1 else 0
    sniff = tt < 4.0 and int(tt * 2) % 2
    cy = bigperson(c, cxp, 59 - jump, (235, 235, 240), arms=2, mouth=happy, legs=(40, 60, 110))
    rect(c, int(cxp) - 2, cy + 7, int(cxp) + 2, cy + 14, (220, 60, 60))
    rect(c, int(cxp) - 3, cy - 5, int(cxp) + 3, cy - 3, (240, 240, 245))
    disc(c, int(cxp) - 2, cy - 7, 2, (240, 240, 245))
    disc(c, int(cxp) + 2, cy - 7, 2, (240, 240, 245))
    disc(c, int(cxp), cy - 8, 2, (240, 240, 245))
    sh = cy + 6
    if 5.6 <= tt < 7.6:
        hands = ((tx - 13, int(ty) + 5), (tx - 12, int(ty) + 3))
    elif happy and tt < 10.1:
        hands = ((int(cxp) - 8, sh - 8), (int(cxp) + 8, sh - 8))
    elif tt < 4.0:
        hands = ((int(cxp) - 6, sh + 6), (int(cxp) + 6 + (2 if sniff else 0), sh + 3))
    else:
        hands = ((int(cxp) - 6, sh + 6), (int(cxp) + 6, sh + 6))
    for sx, (hx, hy) in zip((int(cxp) - 4, int(cxp) + 4), hands):
        line(c, sx, sh, hx, hy, (200, 200, 210))
        rect(c, hx - 1, hy - 1, hx + 1, hy + 1, (220, 60, 60))
    if happy:
        for i in range(6):
            a = i * 1.05 + tt * 2
            if int(tt * 5 + i) % 2:
                c.put(int(tx + cos(a) * 15), int(ty - 2 + sin(a) * 9), (255, 240, 160))
    edge_fade(c, tt, L, 0.45)


# ---------------------------------------------------------------- the Christmas diva
def diva(c, t):
    L = 8.0
    tt = t % L
    p = tt / L
    vgradient(c, (20, 6, 40), (8, 4, 20))
    for i in range(46):  # glitter curtain
        x, y = int(rand("dv", i, 1) * 64), int(rand("dv", i, 2) * 46)
        tw = 0.5 + 0.5 * sin(TAU * (p * (2 + i % 3) + rand("dv", i, 3)))
        c.put(x, y, scale((255, 210, 120) if i % 3 else (255, 130, 200), 0.15 + 0.6 * tw * tw))
    for i, col in enumerate(((255, 80, 120), (90, 160, 255), (255, 210, 90))):  # spotlights
        sx = (8, 56, 32)[i]
        aim = 32 + (18 * sin(TAU * p * (1 + i % 2) + i * 2.1) if i < 2 else 0)
        for y in range(0, 56):
            u = y / 56.0
            cxl = sx + (aim - sx) * u
            w = 1 + u * (9 if i == 2 else 6)
            for x in range(int(cxl - w), int(cxl + w) + 1):
                add(c, x, y, col, (0.20 if i == 2 else 0.16) * (1 - abs(x - cxl) / (w + 1)))
    rect(c, 0, 56, 63, 63, (40, 16, 50))
    hline(c, 0, 63, 56, (120, 60, 140))
    ellipse(c, 32, 58, 16, 2, (90, 70, 110))
    beat = tt * 2
    sway = sin(TAU * p * 4)
    X = 32 + int(round(sway * 1.5))
    red, redd = (225, 20, 45), (150, 10, 35)
    # gown
    for y in range(34, 58):
        u = (y - 34) / 23.0
        w = 3 + u * u * 9 + (1 if y > 55 else 0)
        xo = X - sway * 2.0 * u * 0 + int(round(-sway * 2 * u))
        rect(c, int(xo - w), y, int(xo + w), y, red)
        rect(c, int(xo + w * 0.5), y, int(xo + w), y, redd)
    rect(c, X - 12, 56, X + 12, 57, (240, 240, 245))
    rect(c, X - 4, 26, X + 4, 34, red)
    rect(c, X + 2, 27, X + 4, 34, redd)
    hline(c, X - 4, X + 4, 26, (240, 240, 245))
    hline(c, X - 3, X + 3, 34, (255, 215, 90))
    for i in range(18):  # sequins
        if rand("sq", i, int(tt * 6)) < 0.45:
            y = 27 + int(rand("sq", i, 1) * 28)
            u = max(0, (y - 34) / 23.0)
            w = 3 + u * u * 9
            c.put(int(X - sway * 2 * u + (rand("sq", i, 2) * 2 - 1) * w), y, (255, 235, 200))
    # big hair, behind the head
    hx, hy = X + int(round(sway * 0.6)), 16
    hair, hair2 = (150, 70, 30), (215, 130, 50)
    ellipse(c, hx, hy - 3, 10, 8, hair)
    for d in (-1, 1):
        ellipse(c, hx + d * 8, hy + 4, 3.5, 6, hair)
        ellipse(c, hx + d * 9, hy + 10, 2.5, 3, hair)
        for k in range(4):
            c.put(hx + d * (7 + k % 2 * 2), hy - 2 + k * 4, hair2)
    for k in range(6):
        c.put(hx - 7 + k * 3, hy - 9 + (k % 2), hair2)
    c.put(hx + 6, hy - 9, (255, 240, 200))
    # shoulders, neck, face
    rect(c, X - 5, 24, X + 5, 25, SKIN)
    rect(c, hx - 1, 21, hx + 1, 24, scale(SKIN, 0.9))
    ellipse(c, hx, hy, 5, 5.5, SKIN)
    for k, w in enumerate((5, 4, 2)):
        rect(c, hx - 5, hy - 5 + k, hx - 5 + w, hy - 5 + k, hair)
        rect(c, hx + 5 - w + 2, hy - 5 + k, hx + 5, hy - 5 + k, hair)
    for d in (-1, 1):
        ex = hx + d * 2
        c.put(ex, hy - 1, (40, 25, 40))
        c.put(ex + d, hy - 2, (40, 25, 40))
        c.put(ex, hy - 2, (120, 170, 255))
        c.put(hx + d * 4, hy + 1, (250, 140, 150))
    big = int(beat) % 4 != 3
    rect(c, hx - 1, hy + 2, hx + 1, hy + (4 if big else 2), (215, 20, 55))
    if big:
        c.put(hx, hy + 3, (90, 10, 25))
    c.put(hx - 6, hy + 3, (255, 240, 180))
    c.put(hx + 6, hy + 3, (255, 240, 180))
    # arms: one holds the microphone, one sweeps the air
    line(c, X - 5, 25, X - 8, 30, SKIN)
    line(c, X - 8, 30, hx - 4, hy + 9, SKIN)
    rect(c, hx - 4, hy + 6, hx - 3, hy + 10, (50, 50, 62))
    rect(c, hx - 4, hy + 5, hx - 2, hy + 6, (215, 215, 230))
    aa = -0.9 + 0.5 * sin(TAU * p * 2)
    ex, ey = X + 5 + 6 * cos(aa * 0.5), 25 + 6 * sin(aa * 0.5) - 1
    fx, fy = ex + 6 * cos(aa - 0.5), ey + 6 * sin(aa - 0.5)
    line(c, X + 5, 25, ex, ey, SKIN)
    line(c, ex, ey, fx, fy, SKIN)
    rect(c, int(fx), int(fy) - 1, int(fx) + 1, int(fy), (240, 240, 245))
    for k in range(3):
        if int(tt * 6 + k) % 2:
            c.put(int(fx + cos(k * 2.1 + tt * 5) * 3), int(fy - 2 + sin(k * 2.1 + tt * 5) * 3), (255, 240, 170))
    for i in range(5):
        f = (p * 3 + i / 5) % 1
        col = scale(((255, 220, 90), (255, 140, 200), (140, 220, 255))[i % 3], sin(math.pi * f) ** 0.5)
        side = -1 if i % 2 else 1
        c.glyph(NOTE, int(32 + side * (12 + f * 14) + sin(f * 6 + i) * 2), int(26 - f * 24), col)
    # the crowd
    for x in range(64):
        h = 59 + int(1.5 * sin(x * 1.1) + 1.2 * sin(x * 0.37 + 1))
        rect(c, x, h, x, 63, (6, 4, 12))
    for i in range(6):
        x = 4 + i * 11
        up = int(1.5 + 1.5 * sin(TAU * p * 4 + i * 1.3))
        rect(c, x, 57 - up, x, 60, (6, 4, 12))
        if i % 2 == 0:
            c.put(x, 56 - up, (220, 240, 255) if int(tt * 4 + i) % 3 else (255, 220, 120))


# ---------------------------------------------------------------- flaming the pudding
def pudding(c, t):
    L = 10.0
    tt = t % L
    p = tt / L
    vgradient(c, (30, 12, 20), (16, 8, 14))
    for i in range(12):
        tw = 0.5 + 0.5 * sin(TAU * (p * 2 + i * 0.37))
        c.put(int(rand("pd", i, 1) * 64), int(rand("pd", i, 2) * 30), scale((255, 200, 120), 0.15 + 0.3 * tw))
    rect(c, 0, 54, 63, 63, (120, 26, 36))
    hline(c, 0, 63, 54, (255, 210, 90))
    lit = seg(tt, 2.2, 2.8) * (1 - seg(tt, 7.0, 8.4))
    scared = 2.0 < tt < 7.4
    cx, base = 32, 51
    if lit > 0:
        glow(c, cx, 36, 30, (60, 90, 255), 0.4 * lit)
        for x in range(cx - 17, cx + 18):  # blue flames licking round it
            n = 0.5 + 0.25 * sin(x * 1.1 + TAU * tt * 2) + 0.25 * sin(x * 0.6 - TAU * tt * 3)
            dome = math.sqrt(max(0, 1 - ((x - cx) / 18.0) ** 2))
            top = base - dome * 24 - 2
            h = int((4 + 8 * n) * lit)
            for j in range(h):
                u = j / max(1, h)
                col = (190, 220, 255) if u < 0.2 else (70, 130, 255) if u < 0.65 else (130, 70, 230)
                c.put(x, int(top - j + 2), col)
    ellipse(c, cx, 52, 22, 2.5, (200, 205, 220))
    hline(c, cx - 16, cx + 16, 53, (140, 146, 170))
    br, brd = (96, 52, 30), (64, 34, 22)
    for dy in range(0, 24):
        w = 17 * math.sqrt(max(0, 1 - ((dy - 4) / 20.5) ** 2)) if dy > 4 else 17
        y = base - dy
        rect(c, int(cx - w), y, int(cx + w), y, br)
        rect(c, int(cx + w * 0.55), y, int(cx + w), y, brd)
    for i in range(16):
        a, b = rand("pf", i, 1), rand("pf", i, 2)
        y = base - 1 - int(b * 13)
        x = cx + int((a * 2 - 1) * 14)
        c.put(x, y, (200, 60, 50) if i % 3 == 0 else (40, 22, 16) if i % 3 == 1 else (230, 170, 60))
    # icing
    for x in range(cx - 13, cx + 14):
        dome = math.sqrt(max(0, 1 - ((x - cx) / 14.0) ** 2))
        top = base - 12 - dome * 12
        drip = 3 + int(2.5 * (0.5 + 0.5 * sin(x * 0.9 + 1))) + (2 if x % 6 == 0 else 0)
        rect(c, x, int(top), x, int(base - 18 + drip - (1 - dome) * 3), (225, 225, 232))
    # holly
    hb = int(round(sin(TAU * tt * (3 if lit > 0.3 else 1)) * (1 if lit > 0.3 else 0.4)))
    for d in (-1, 1):
        for k in range(5):
            w = (1, 2, 2, 1, 0)[k]
            rect(
                c, cx + d * (1 + k) - 0, 24 - k + hb - w // 2 - 1, cx + d * (1 + k), 24 - k + hb + w // 2, (20, 140, 60)
            )
    rect(c, cx - 1, 23 + hb, cx, 24 + hb, (230, 35, 45))
    c.put(cx + 1, 25 + hb, (230, 35, 45))
    # a face
    ey = 43
    blink = 0.3 < tt % 2.7 < 0.42 and not scared
    for d in (-1, 1):
        ex = cx + d * 5
        if scared:
            disc(c, ex, ey, 2, (245, 245, 245))
            c.put(ex + (1 if tt < 2.6 else 0), ey + (0 if tt > 2.6 else 0), (20, 15, 15))
        elif blink:
            hline(c, ex - 1, ex + 1, ey, (20, 15, 15))
        else:
            rect(c, ex - 1, ey - 1, ex, ey + 1, (20, 15, 15))
            c.put(ex - 1, ey - 1, (245, 245, 245))
        c.put(cx + d * 9, ey + 2, (220, 110, 110))
    if scared:
        ellipse(c, cx, ey + 4, 1.6, 1.6, (40, 12, 12))
    else:
        hline(c, cx - 2, cx + 2, ey + 4, (30, 12, 12))
        c.put(cx - 3, ey + 3, (30, 12, 12))
        c.put(cx + 3, ey + 3, (30, 12, 12))
    # the match
    if tt < 3.2:
        q = ease(seg(tt, 0.3, 2.0)) - ease(seg(tt, 2.5, 3.2))
        mx, my = 66 - 20 * q, 14 + 12 * q
        line(c, mx, my, mx + 12, my - 8, (220, 190, 140))
        c.put(int(mx), int(my), (200, 40, 40))
        fl = int(tt * 8) % 2
        c.put(int(mx), int(my) - 1, (255, 200, 60))
        c.put(int(mx) - fl, int(my) - 2, (255, 245, 190))
        glow(c, mx, my - 1, 5, (255, 180, 60), 0.5)
    if 7.4 < tt < 9.4:  # phew
        for i in range(5):
            f = seg(tt, 7.4, 9.4)
            c.put(int(cx - 8 + i * 4 + sin(f * 6 + i) * 2), int(22 - f * 16 - i % 2 * 2), scale((160, 160, 180), 1 - f))
    if 8.2 < tt < 9.6:
        tiny(c, "PHEW", 5, 30 - int((tt - 8.2) * 3), (255, 225, 140))


SCENES = {  # name -> (seconds per loop, render(canvas, t))
    "toy_factory": (8, toy_factory),
    "decorate": (14, decorate),
    "crackers": (10, crackers),
    "stockings": (12, stockings),
    "candles": (12, candles),
    "turkey": (12, turkey),
    "diva": (8, diva),
    "pudding": (10, pudding),
    "train": (12, train),
}
