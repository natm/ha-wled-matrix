"""Christmas scenes out in the snow and the night sky."""

import math

from ...utils.canvas import scale
from ...utils.draw import TAU, add, disc, ease, ellipse, glow, hline, line, mix, rect, ring, seg, tri, vgradient
from ...utils.noise import rand
from .common import NOTE
from .gfx import (
    PAL,
    SKIN,
    SNOW,
    SNOW_D,
    bigperson,
    cos,
    edge_fade,
    person,
    pine,
    pine_rot,
    sin,
    sky,
    snow,
    snowground,
    sprite,
    stars,
    tiny,
)

SANTA = [
    "..W........",
    ".WRRR......",
    "..RRRRR....",
    "..WWWWWW...",
    "..SSSKS....",
    "..WSSSSP...",
    "..WWWWWW...",
    ".RRWWWWRR..",
    "RRRRWWRRRR.",
    "RRKKKYKKRS.",
    "SRRRRRRRR..",
    ".RRRRRRRR..",
]


SANTA_LEGS = (["..RR..RR...", "..KK..KK...", "..KKK.KKK.."], ["...RRRR....", "...KKKK....", "...KKKKK..."])


def santa(c, x, y, frame=0, flip=False):
    """Santa, 11x15, top-left at (x, y), facing right unless flipped."""
    sprite(c, SANTA + SANTA_LEGS[frame % 2], x, y, PAL, flip)


# ---------------------------------------------------------------- silhouettes across the moon
DEER_SIL = (
    [
        ".......k.k.",
        ".......kkk.",
        "........k..",
        "........kkk",
        "k......kk..",
        ".kkkkkkkk..",
        ".kkkkkkkk..",
        "..k....k...",
        ".k......k..",
        "k........k.",
    ],
    [
        ".......k.k.",
        ".......kkk.",
        "........k..",
        "........kkk",
        "k......kk..",
        ".kkkkkkkk..",
        ".kkkkkkkk..",
        "..k....k...",
        "...k..k....",
        "...k..k....",
    ],
)


SLEIGH_SIL = [
    ".......kk......",
    "......kkk......",
    ".....kkkk......",
    "..kk.kkkk.....k",
    ".kkkk.kkkkk..kk",
    "kkkkkkkkkkk.kk.",
    "kkkkkkkkkkkkk..",
    ".kkkkkkkkkkk...",
    "..k.......k...k",
    "kkkkkkkkkkkkkk.",
]


MSG = "MERRY CHRISTMAS TO ALL, AND TO ALL A GOOD NIGHT"


def sleigh_moon(c, t):
    L = 16.0
    tt = t % L
    p = tt / L
    sky(c, (2, 4, 26), (6, 14, 52))
    stars(c, p, 34, "sm", 64, (120, 160, 255))
    mx, my, r = 32, 28, 25
    glow(c, mx, my, 31, (90, 80, 40), 0.9)
    disc(c, mx, my, r, (214, 198, 130))
    for cx, cy, cr in ((22, 18, 5), (40, 14, 3), (44, 30, 6), (26, 38, 4), (36, 44, 3), (16, 30, 2), (33, 24, 2)):
        disc(c, cx, cy, cr, (190, 174, 112))
        disc(c, cx - 1, cy - 1, max(1, cr - 2), (200, 184, 120))
    sil = {"k": (10, 8, 20)}
    for lap in (0,):
        x = -60 + ((p * 2) % 1) * 128
        y = 22 - 3 * sin(math.pi * ((p * 2) % 1))
        for k in range(4):
            dx = x + 16 + k * 10
            ph = TAU * (tt * 1.5 - k * 0.22)
            dy = y + 1 - 2.2 * sin(ph)
            sprite(c, DEER_SIL[0 if sin(ph) > -0.2 else 1], dx, dy, sil)
            if k == 0:
                line(c, x + 14, y + 6, dx + 1, dy + 5, sil["k"])
            else:
                line(c, dx - 3, y + 6 - 2.2 * sin(ph + 0.22 * TAU) * 0 + 0, dx + 1, dy + 5, sil["k"])
        sprite(c, SLEIGH_SIL, x, y + 1 + sin(TAU * tt * 1.5 + 1) * 1.0, sil)
        for i in range(10):
            if rand("sp", i, int(tt * 10)) < 0.6:
                c.put(int(x - 2 - i * 2.4), int(y + 10 + sin(i * 1.7) * 2), scale((255, 235, 150), 1 - i / 12))
    rect(c, 0, 56, 63, 63, (3, 5, 26))
    w = len(MSG) * 4 + 64
    for ch_i, ch in enumerate(MSG):
        x = 64 + ch_i * 4 - int(p * w)
        if -4 < x < 64:
            tiny(c, ch, x, 58, (255, 215, 110))


# ---------------------------------------------------------------- down the chimney
def chimney(c, t):
    L = 12.0
    tt = t % L
    p = tt / L
    sky(c, (3, 4, 22), (16, 22, 60))
    stars(c, p, 24, "ch", 40)
    disc(c, 10, 10, 5, (220, 210, 150))
    disc(c, 12, 9, 4, (5, 7, 28))
    rect(c, 0, 46, 63, 63, (70, 24, 28))
    for y in range(47, 64, 4):
        hline(c, 0, 63, y + 3, (40, 12, 18))
        for x in range((y // 4 % 2) * 4, 64, 8):
            rect(c, x, y, x, y + 2, (40, 12, 18))
    for x in range(64):
        rect(c, x, 43, x, 45 + (1 if (x * 7) % 5 < 2 else 0), SNOW if x % 9 else SNOW_D)
    hline(c, 0, 63, 43, (200, 210, 235))

    def chim():
        rect(c, 38, 22, 51, 45, (150, 62, 40))
        for y in range(22, 46, 3):
            hline(c, 38, 51, y, (95, 38, 28))
            for x in range(38 + (y // 3 % 2) * 3, 52, 6):
                rect(c, x, y, x, y + 2, (95, 38, 28))
        rect(c, 36, 19, 53, 21, (175, 85, 55))
        hline(c, 36, 53, 19, SNOW)
        rect(c, 39, 19, 50, 20, (20, 10, 10))

    if tt < 2.8:
        sx, sy, fr, front = -12 + tt * 12, 28, int(tt * 5), True
    elif tt < 3.8:
        q = (tt - 2.8) / 1.0
        sx, sy, fr, front = 21.6 + q * 17.4, 28 - 20 * q - 9 * sin(math.pi * q), 1, True
    elif tt < 4.6:
        sx, sy, fr, front = 39, 8, 0, False
    elif tt < 6:
        sx, sy, fr, front = 39, 8 + ease((tt - 4.6) / 1.4) * 16, 0, False
    elif tt < 8.4:
        sx, sy, fr, front = 39, 30, 0, False
    elif tt < 9.4:
        sx, sy, fr, front = 39, 24 - ease((tt - 8.4) / 1.0) * 16, 0, False
    elif tt < 10.4:
        q = (tt - 9.4) / 1.0
        sx, sy, fr, front = 39 + q * 14, 8 + 20 * q - 9 * sin(math.pi * q), 1, True
    else:
        sx, sy, fr, front = 53 + (tt - 10.4) * 12, 28, int(tt * 5), True
    sack = tt < 6

    def draw_santa():
        if sy < 22 or front:
            if sack:
                disc(c, sx, sy + 8, 3, (150, 100, 50))
                c.put(int(sx) + 1, int(sy) + 4, (110, 70, 30))
            santa(c, sx, sy, fr)

    if not front:
        draw_santa()
    chim()
    if not front:  # redraw the part of Santa above the rim, then the rim's front lip over his boots
        pass
    if front:
        draw_santa()
    if 5.6 < tt < 8.8:
        k = sin(math.pi * seg(tt, 5.6, 8.8))
        glow(c, 45, 18, 9, (255, 190, 60), 0.9 * k)
        for i in range(8):
            f = ((tt - 5.6) * 0.8 + i / 8) % 1
            c.put(int(45 + sin(i * 2.4 + f * 4) * (2 + f * 6)), int(18 - f * 16), scale((255, 225, 120), (1 - f) * k))
        if 6.3 < tt < 8.3:
            tiny(c, "HO HO", 12, int(22 - (tt - 6.3) * 4), scale((255, 220, 120), sin(math.pi * seg(tt, 6.3, 8.3))))
    snow(c, p, 26, "ch")


# ---------------------------------------------------------------- felling the tree
def tree_felling(c, t):
    L = 12.0
    tt = t % L
    p = tt / L
    sky(c, (4, 6, 26), (30, 40, 86))
    stars(c, p, 16, "tf", 24)
    sc = 64 * seg(tt, 8.2, 12)
    for k in (0, 1, 2):
        for wx, h in ((8, 20), (40, 24), (56, 17), (22, 14)):
            pine(c, int(wx + 64 * k - sc * 0.5) - 32, 50, h, (10, 60, 50), (7, 44, 44), (70, 90, 130))
    snowground(c, 52, 1.2, 0.2, -sc * 0.2)
    chops = min(5, int(tt + 0.5)) if tt < 5 else 5
    f = tt % 1.0
    hit = tt < 5 and 0.5 <= f < 0.68
    for k in (0, 1):
        bx = int(28 + 64 * k - sc)
        if k == 1 or tt < 5:
            dx = (1 if int(tt * 30) % 2 else -1) if (hit and k == 0) else 0
            pine(c, bx + dx, 52, 34, snowc=(190, 205, 235), hw=10)
            if k == 0:
                rect(c, bx - 1, 50, bx - 1 + min(2, chops // 2), 50, (230, 200, 140))
        else:
            q = seg(tt, 5, 6.5)
            ang = (math.pi / 2) * q * q
            if tt > 6.5:
                ang -= 0.08 * sin(math.pi * seg(tt, 6.5, 6.9))
            pine_rot(c, bx + 2 * sin(ang), 49 - 3 * sin(ang), 34, ang, snowc=(190, 205, 235), hw=10)
            rect(c, bx - 1, 50, bx + 1, 52, (95, 60, 30))
            hline(c, bx - 1, bx + 1, 50, (230, 200, 140))
            if 6.4 < tt < 7.4:
                q = (tt - 6.4) / 1.0
                for i in range(14):
                    c.put(
                        int(bx + 4 + i * 2.2 + sin(i) * 2),
                        int(51 - q * (6 + (i * 5) % 7) + q * q * 6),
                        scale((220, 230, 250), 1 - q),
                    )
    mx = 18
    if tt < 5:
        a = -2.3 + 2.5 * ease(seg(f, 0.3, 0.5)) if f < 0.7 else 0.2 - 2.5 * ease(seg(f, 0.7, 1.0))
        top = person(c, mx, 52, (200, 40, 40), (120, 80, 40), arms=2, scarf=(240, 200, 60))
        hx, hy = mx + 3 + 6 * cos(a), top + 1 + 6 * sin(a)
        line(c, mx + 3, top + 1, hx, hy, (170, 120, 60))
        rect(c, int(round(hx)) - 1, int(round(hy)) - 1, int(round(hx)), int(round(hy)), (200, 205, 220))
        if hit:
            q = (f - 0.5) / 0.18
            for i in range(4):
                c.put(int(26 - q * (3 + i * 2)), int(49 - q * (2 + i) + q * q * 3), (240, 210, 150))
            for i in range(6):
                c.put(bx_snow(i), int(24 + i * 3 + q * 8), (220, 230, 250))
    elif tt < 6.9:
        person(c, mx - 2 * seg(tt, 5, 5.5), 52, (200, 40, 40), (120, 80, 40), arms=0, scarf=(240, 200, 60))
    elif tt < 8.2:
        person(c, mx - 2, 52 - int(abs(sin((tt - 6.9) * TAU * 1.5)) * 2), (200, 40, 40), (120, 80, 40), arms=1,
               scarf=(240, 200, 60))  # fmt: skip
    else:
        top = person(c, mx - 2 + 2 * seg(tt, 8.2, 9), 52, (200, 40, 40), (120, 80, 40), step=tt * 3, arms=2,
                     scarf=(240, 200, 60))  # fmt: skip
        line(c, mx + 3, top + 1, mx + 1, top - 5, (170, 120, 60))
        rect(c, mx, top - 6, mx + 1, top - 5, (200, 205, 220))
    snow(c, p, 24, "tf")


def bx_snow(i):
    return 22 + (i * 5) % 13


def carols(c, t):
    L = 8.0
    tt = t % L
    p = tt / L
    sky(c, (3, 4, 20), (14, 16, 44))
    stars(c, p, 14, "ca", 20)
    # the house behind, with a lit window and a wreath on the door
    rect(c, 30, 14, 63, 55, (44, 22, 26))
    for y in range(17, 55, 4):
        hline(c, 30, 63, y, (34, 16, 20))
    rect(c, 26, 10, 63, 13, SNOW_D)
    hline(c, 26, 63, 10, SNOW)
    rect(c, 48, 22, 59, 34, (255, 190, 70))
    rect(c, 53, 22, 54, 34, (90, 50, 30))
    hline(c, 48, 59, 28, (90, 50, 30))
    glow(c, 54, 28, 12, (255, 170, 50), 0.25)
    rect(c, 33, 28, 43, 55, (30, 70, 44))
    ring(c, 38, 36, 3, (20, 150, 60))
    c.put(38, 33, (230, 30, 30))
    c.put(43 - 2, 44, (230, 190, 60))
    snowground(c, 56, 1, 0.3)
    # lamp post
    rect(c, 6, 20, 7, 56, (30, 30, 40))
    rect(c, 4, 13, 9, 19, (255, 215, 110))
    rect(c, 3, 12, 10, 12, (30, 30, 40))
    rect(c, 5, 10, 8, 11, (30, 30, 40))
    glow(c, 6, 16, 14, (255, 190, 80), 0.5 + 0.05 * sin(TAU * p * 8))
    beat = tt * 2
    sing = (0.15 < beat % 1 < 0.8, 0.0 < (beat * 0.5) % 1 < 0.6, 0.3 < beat % 1 < 0.95)
    looks = (((60, 110, 220), (230, 60, 60), "beanie", (240, 200, 60), 10),
             ((200, 50, 60), (20, 20, 30), "top", (40, 160, 80), 12),
             ((40, 150, 90), (240, 150, 40), "beanie", (220, 60, 60), 8))  # fmt: skip
    for i, (coat, hat, style, scarf, tall) in enumerate(looks):
        x = 18 + i * 14
        sway = int(round(sin(TAU * (p * 4) + i * 2.1)))
        bob = 1 if (int(beat) + i) % 2 == 0 and beat % 1 < 0.3 else 0
        bigperson(c, x + sway, 58 - bob + (1 if i == 1 else 0), coat, hat, style, scarf, sing[i], True, tall=tall)
    for i in range(5):
        f = (p * 2 + i / 5) % 1
        x = 16 + (i * 11) % 34 + sin(f * 6 + i) * 2.5
        y = 28 - f * 26
        col = scale(((255, 220, 90), (255, 140, 160), (140, 220, 255))[i % 3], sin(math.pi * f) ** 0.5)
        c.glyph(NOTE, int(x), int(y), col)
    snow(c, p, 30, "ca")


# ---------------------------------------------------------------- reindeer run
def reindeer_run(c, t):
    L = 8.0
    tt = t % L
    p = tt / L
    sky(c, (2, 4, 20), (8, 20, 46))
    stars(c, p, 22, "rr", 30)
    for x in range(64):  # aurora
        y0 = 9 + 4 * sin(x * 0.11 + TAU * p) + 2 * sin(x * 0.29 - TAU * p * 2)
        k = 0.5 + 0.5 * sin(x * 0.4 + TAU * p * 3)
        for j in range(9):
            add(c, x, int(y0) + j, (20, 190, 110) if j < 5 else (60, 80, 190), 0.42 * (1 - j / 9) * (0.4 + 0.6 * k))
    for x in range(64):  # far hills
        wx = x + p * 64
        h = int(38 + 4 * sin(wx * TAU / 64) + 2 * sin(wx * TAU / 32 + 1))
        rect(c, x, h, x, 50, (22, 30, 70))
    sc = p * 128
    for k in range(4):
        for wx, h in ((10, 18), (34, 13), (52, 16)):
            pine(c, int(wx + 64 * k - sc) - 64 + 64, 49, h, (10, 70, 50), (6, 50, 42), (90, 110, 150))
    snowground(c, 52, 1.2, TAU / 32, -p * TAU * 6)
    ph = TAU * p * 12
    bob = sin(ph * 1 + 1.0) * 1.5
    bx, by = 30, 33 + bob
    body, darkc, hoof = (165, 105, 50), (105, 65, 32), (30, 22, 22)

    def leg(hx, hy, phase, col):
        a = 0.75 * sin(ph + phase)
        kx, ky = hx + 5 * sin(a), hy + 5 * cos(a)
        b = a - 0.9 * max(0.0, cos(ph + phase)) - 0.15
        fx, fy = kx + 6 * sin(b), ky + 6 * cos(b)
        line(c, hx, hy, kx, ky, col)
        line(c, hx + 1, hy, kx + 1, ky, col)
        line(c, kx, ky, fx, fy, col)
        c.put(int(round(fx)), int(round(fy)), hoof)

    leg(bx - 8, by + 3, 0.6, darkc)
    leg(bx + 7, by + 3, 0.6 + math.pi * 0.85, darkc)
    ellipse(c, bx, by, 10, 5, body)
    ellipse(c, bx, by + 3, 7, 2, (200, 160, 110))
    rect(c, bx - 12, int(by) - 4, bx - 10, int(by) - 2, (230, 230, 235))
    for i in range(9):  # neck
        rect(c, bx + 7 + i // 2, int(by) - 3 - i, bx + 12 + i // 2, int(by) - 3 - i, body)
    hx0, hy0 = bx + 16, int(by) - 14
    ellipse(c, hx0, hy0, 4.5, 3, body)
    rect(c, hx0 + 3, hy0, hx0 + 6, hy0 + 2, body)
    rect(c, hx0 + 6, hy0, hx0 + 7, hy0 + 1, hoof)
    c.put(hx0 + 1, hy0 - 1, (20, 15, 15))
    c.put(hx0 - 3, hy0 - 3, darkc)
    c.put(hx0 - 4, hy0 - 4, darkc)
    ant = (215, 180, 110)
    for dx in (0, 2):
        line(c, hx0 - 1 + dx, hy0 - 3, hx0 - 3 + dx, hy0 - 10, ant)
        line(c, hx0 - 2 + dx, hy0 - 6, hx0 + 2 + dx, hy0 - 9, ant)
        line(c, hx0 - 3 + dx, hy0 - 9, hx0 - 6 + dx, hy0 - 12, ant)
    for i in range(6):  # harness with bells
        c.put(bx + 9 + i // 2, int(by) - 6 + i, (220, 30, 40))
        c.put(bx + 10 + i // 2, int(by) - 6 + i, (220, 30, 40))
    c.put(bx + 12, int(by) + 1, (255, 215, 70) if int(tt * 6) % 2 else (255, 250, 200))
    rect(c, bx - 5, int(by) - 5, bx + 3, int(by) - 2, (200, 30, 40))
    hline(c, bx - 5, bx + 3, int(by) - 2, (255, 210, 70))
    leg(bx - 6, by + 3, 0, body)
    leg(bx + 9, by + 3, math.pi * 0.85, body)
    for i in range(6):
        f = (p * 12 + i / 6) % 1
        c.put(int(bx - 8 - f * 16 - i), int(50 - sin(f * math.pi) * (3 + i % 3)), scale((220, 230, 250), 1 - f))
    snow(c, p, 26, "rr", wind=-1)


# ---------------------------------------------------------------- building a snowman
def snowman(c, t):
    L = 14.0
    tt = (t + 2.0) % L
    p = tt / L
    sky(c, (4, 8, 30), (24, 40, 90))
    stars(c, p, 16, "sn", 26)
    for wx, h in ((6, 16), (18, 11), (58, 14)):
        pine(c, wx, 50, h, (10, 66, 50), (6, 46, 42), (90, 110, 150))
    snowground(c, 54, 1, 0.15)
    ball, shade = (200, 210, 235), (130, 145, 190)

    def sball(x, y, r, spin=None):
        disc(c, x, y, r, ball)
        for dy in range(-int(r), int(r) + 1):
            w = math.sqrt(max(0, r * r - dy * dy))
            if w > 1.5:
                rect(c, int(round(x + w * 0.45)), int(round(y)) + dy, int(round(x + w)), int(round(y)) + dy, shade)
        if spin is not None and r > 2:
            c.put(int(round(x + (r - 1.5) * cos(spin))), int(round(y + (r - 1.5) * sin(spin))), shade)

    X = 44
    kid = [0.0, 0, 1, False]  # x, arms, face, walking
    # (start, roll end, hop end, start x, stop x, final radius, rest y)
    plan = ((0.0, 3.0, 3.0, 6, X, 8, 46), (4.2, 6.5, 7.2, 10, 27, 6, 34), (8.2, 9.9, 10.6, 10, 30, 4, 25))
    for i, (a, b, d, x0, x1, r1, ry) in enumerate(plan):
        if tt < a:
            continue
        if tt < b:
            q = (tt - a) / (b - a)
            r = 1.5 + (r1 - 1.5) * q
            x = x0 + (x1 - x0) * q
            sball(x, 54 - r, r, (x / max(1.0, r)))
            kid = [x - r - 3, 2, 1, True]
        elif tt < d:
            q = (tt - b) / (d - b)
            x = x1 + (X - x1) * q
            y = (54 - r1) + (ry - (54 - r1)) * q - 8 * sin(math.pi * q)
            sball(x, y, r1)
            kid = [x1 - r1 - 3, 1, 1, False]
        else:
            sball(X, ry, r1)
            if tt < (plan[i + 1][0] if i < 2 else 10.6):
                back = plan[i + 1][3] - 5
                q = seg(tt, d, plan[i + 1][0])
                kid = [(x1 - r1 - 3) + (back - (x1 - r1 - 3)) * q, 0, -1, True]
    if tt >= 10.6:
        kid = [22, 0, 1, False]
    if tt > 11.0:  # hat drops on
        hy = min(20, 4 + (tt - 11.0) * 40)
        rect(c, X - 3, int(hy) - 5, X + 3, int(hy), (25, 25, 35))
        rect(c, X - 5, int(hy), X + 5, int(hy), (25, 25, 35))
        hline(c, X - 3, X + 3, int(hy) - 1, (210, 40, 50))
    if tt > 10.7:
        blink = 12.6 < tt < 12.8
        if not blink:
            c.put(X - 2, 24, (15, 15, 20))
        c.put(X + 1, 24, (15, 15, 20))
        for i in range(3):
            c.put(X - 2 + i * 2 - (1 if i == 2 else 0), 27 + (1 if i == 1 else 0), (15, 15, 20))
    if tt > 11.5:
        rect(c, X - 5, 25, X - 1, 25, (255, 130, 30))
        hline(c, X - 4, X + 4, 29, (220, 40, 50))
        rect(c, X + 2, 30, X + 3, 33, (220, 40, 50))
        for i in range(3):
            c.put(X - 1, 33 + i * 3, (15, 15, 20))
    if tt > 12.0:
        wave = int(sin(TAU * tt * 1.5) * 2) if tt > 12.3 else 0
        line(c, X - 6, 34, X - 12, 30, (110, 70, 40))
        c.put(X - 12, 28, (110, 70, 40))
        line(c, X + 6, 34, X + 12, 29 + wave, (110, 70, 40))
        c.put(X + 13, 27 + wave, (110, 70, 40))
        c.put(X + 11, 27 + wave, (110, 70, 40))
    if tt > 12.3:
        kid[1] = 1
        kid[0] = 22
        jump = int(abs(sin(TAU * (tt - 12.3) * 1.5)) * 3)
    else:
        jump = 0
    person(c, kid[0], 54 - jump, (230, 120, 30), (60, 120, 230), step=tt * 4 if kid[3] else None, arms=kid[1],
           face=kid[2], scarf=(240, 220, 80), bobble=(240, 240, 240), legs=(50, 50, 110))  # fmt: skip
    snow(c, p, 30, "sn")
    edge_fade(c, tt, L, 0.5)


# ---------------------------------------------------------------- nativity
CAMEL = [
    "....Y.....",
    "....q.....",
    "...qq...cc",
    "..qqqq..c.",
    ".cccccccc.",
    ".cccccc...",
    ".c...c....",
    ".c...c....",
]


def nativity(c, t):
    L = 12.0
    tt = t % L
    p = tt / L
    sky(c, (2, 3, 22), (18, 20, 60), 40)
    stars(c, p, 30, "nt", 30)
    # distant dune and the three kings
    for x in range(64):
        h = int(31 + 3 * sin(x * 0.09 + 1) + 1.5 * sin(x * 0.2))
        rect(c, x, h, x, 44, (30, 26, 50))
    for i, col in enumerate(((190, 50, 60), (60, 160, 90), (150, 80, 200))):
        f = (p + i * 0.11) % 1
        x = int(-12 + f * 90)
        y = int(31 + 3 * sin((x + 5) * 0.09 + 1) + 1.5 * sin((x + 5) * 0.2)) - 8 + (int(tt * 3 + i) % 2)
        sprite(c, CAMEL, x, y, {"c": (70, 54, 60), "q": scale(col, 0.6), "Y": (230, 190, 70)})
    vgradient(c, (58, 44, 30), (36, 26, 20), 44, 63)
    # the star
    pulse = 0.5 + 0.5 * sin(TAU * p * 6)
    sx, sy = 32, 8
    for y in range(sy, 24):
        add(c, sx, y, (255, 230, 150), 0.35 * (1 - (y - sy) / 18))
        add(c, sx - 1, y, (255, 230, 150), 0.12 * (1 - (y - sy) / 18))
        add(c, sx + 1, y, (255, 230, 150), 0.12 * (1 - (y - sy) / 18))
    glow(c, sx, sy, 8, (255, 220, 120), 0.5 + 0.3 * pulse)
    n = 4 + int(pulse * 3.5)
    for i in range(1, n):
        col = scale((255, 240, 180), 1 - i / (n + 1))
        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            c.put(sx + dx * i, sy + dy * i, col)
        if i < n // 2 + 1:
            for dx, dy in ((1, 1), (-1, -1), (1, -1), (-1, 1)):
                c.put(sx + dx * i, sy + dy * i, scale(col, 0.7))
    c.put(sx, sy, (255, 255, 240))
    # the stable
    rect(c, 15, 34, 49, 55, (44, 26, 14))
    glow(c, 32, 48, 16, (255, 180, 70), 0.35 + 0.08 * pulse)
    for i in range(12):
        w = int(24 * (i + 1) / 12)
        rect(c, 32 - w, 23 + i, 32 + w, 23 + i, (150, 105, 45) if i % 3 else (110, 75, 30))
    rect(c, 13, 35, 15, 56, (100, 62, 30))
    rect(c, 49, 35, 51, 56, (100, 62, 30))
    # Mary
    tri(c, 24, 42, 14, 5, (50, 90, 210))
    rect(c, 23, 40, 25, 42, SKIN)
    rect(c, 22, 39, 25, 39, (80, 130, 240))
    rect(c, 21, 40, 22, 44, (80, 130, 240))
    c.put(25, 41, (40, 25, 25))
    # Joseph
    rect(c, 39, 42, 43, 55, (150, 95, 50))
    rect(c, 40, 38, 42, 41, SKIN)
    rect(c, 40, 37, 42, 37, (90, 55, 30))
    rect(c, 40, 41, 42, 42, (90, 55, 30))
    c.put(40, 39, (40, 25, 25))
    rect(c, 45, 36, 45, 55, (120, 80, 40))
    c.put(44, 36, (120, 80, 40))
    c.put(44, 46, SKIN)
    # the manger
    line(c, 28, 55, 35, 49, (120, 75, 35))
    line(c, 36, 55, 29, 49, (120, 75, 35))
    rect(c, 28, 48, 36, 50, (220, 180, 70))
    rect(c, 30, 46, 35, 48, (235, 235, 240))
    rect(c, 29, 46, 30, 47, SKIN)
    ring(c, 29.5, 45.5, 3, scale((255, 225, 110), 0.6 + 0.4 * pulse))
    # a sheep and a donkey
    nod = 1 if (tt % 3) < 0.6 else 0
    ellipse(c, 7, 52, 4, 3, (175, 175, 185))
    rect(c, 10, 49 + nod, 12, 51 + nod, (40, 35, 40))
    c.put(4, 56, (40, 35, 40))
    c.put(9, 56, (40, 35, 40))
    ellipse(c, 58, 50, 4, 3, (110, 105, 115))
    rect(c, 52, 45, 55, 48, (110, 105, 115))
    ear = 1 if (tt % 4) < 0.4 else 0
    rect(c, 54, 42 + ear, 54, 44, (110, 105, 115))
    rect(c, 56, 42, 56, 44, (110, 105, 115))
    rect(c, 51, 47, 52, 48, (190, 185, 190))
    c.put(53, 46, (20, 15, 15))
    rect(c, 55, 53, 55, 56, (80, 76, 86))
    rect(c, 61, 53, 61, 56, (80, 76, 86))


# ---------------------------------------------------------------- Christmas market
def market(c, t):
    L = 10.0
    tt = t % L
    p = tt / L
    sky(c, (3, 4, 20), (18, 14, 42))
    stars(c, p, 14, "mk", 14)
    pine(c, 31, 42, 30, (10, 85, 48), (6, 58, 36), hw=8, tiers=4)
    for i in range(12):
        if rand("mt", i, int(tt * 3)) < 0.7:
            y = 16 + int(rand("mt", i, "y") * 22)
            c.put(31 + int((rand("mt", i, "x") * 2 - 1) * (1 + (y - 14) * 0.25)), y, PAL["RYCP"[i % 4]])
    c.put(31, 11, (255, 220, 90))
    snowground(c, 55, 1, 0.25)

    def stall(x0, x1, c1, c2):
        rect(c, x0 + 1, 26, x1 - 1, 43, (46, 26, 18))
        glow(c, (x0 + x1) // 2, 30, 13, (255, 170, 60), 0.3)
        rect(c, x0, 24, x0 + 1, 54, (100, 64, 34))
        rect(c, x1 - 1, 24, x1, 54, (100, 64, 34))
        for y in range(16, 26):
            e = 2 if y > 18 else 1 if y > 16 else 0
            for x in range(x0 - e, x1 + e + 1):
                if y < 24 or (x - x0) % 4 < 2:
                    c.put(x, y, c1 if ((x - x0 + 40) // 4) % 2 else c2)
        hline(c, x0, x1, 15, SNOW)

    stall(2, 27, (200, 40, 45), (150, 140, 130))
    stall(36, 61, (30, 140, 75), (150, 140, 130))
    person(c, 10, 45, (160, 60, 150), (230, 200, 60), arms=0)
    person(c, 50, 45, (200, 120, 40), (200, 40, 40), arms=3 if (tt % 5) < 1.5 else 0, face=-1, bobble=(240, 240, 240))
    for x0, x1 in ((2, 27), (36, 61)):
        rect(c, x0 - 1, 40, x1 + 1, 42, (150, 100, 50))
        rect(c, x0, 43, x1, 54, (80, 46, 26))
        for x in range(x0 + 4, x1, 5):
            rect(c, x, 44, x, 54, (60, 34, 20))
    # mulled wine: a steaming pot and mugs
    rect(c, 17, 35, 23, 39, (70, 70, 84))
    hline(c, 17, 23, 35, (150, 30, 50))
    for i in range(5):
        f = (p * 4 + i / 5) % 1
        c.put(int(20 + sin(f * 7 + i * 2) * 2), int(34 - f * 9), scale((170, 170, 190), 1 - f))
    for x in (4, 7):
        rect(c, x, 38, x + 1, 39, (220, 60, 60))
    # gingerbread hearts and candy canes hanging
    for i, x in enumerate((39, 44, 56)):
        sw = int(round(sin(TAU * p * 3 + i)))
        c.put(x + sw, 27, (90, 60, 40))
        rect(c, x - 1 + sw, 28, x + 1 + sw, 29, (200, 50, 70))
        c.put(x + sw, 30, (200, 50, 70))
        c.put(x + sw, 28, (240, 220, 220))
    for x in (40, 43, 57):
        rect(c, x, 37, x, 39, (230, 230, 230))
        c.put(x, 38, (220, 40, 40))
        c.put(x + 1, 36, (220, 40, 40))
    # string lights
    for i in range(17):
        x = i * 4
        y = 5 + int(4 * sin(math.pi * ((x % 32) / 32)))
        c.put(x, y - 1, (50, 50, 60))
        on = (i + int(tt * 3)) % 3 != 0
        col = PAL["RYGCP"[i % 5]]
        c.put(x, y, col if on else scale(col, 0.25))
        if on:
            add(c, x, y + 1, col, 0.35)
    # shoppers strolling past
    walkers = (
        ((60, 110, 220), (230, 60, 60), 1, 1, 0.0, 61, False),
        ((220, 180, 60), (40, 150, 90), -1, 1, 0.45, 62, False),
        ((230, 90, 140), (240, 240, 240), 1, 2, 0.3, 60, True),
    )
    for i, (coat, hat, d, n, o, y, small) in enumerate(walkers):
        f = (p * n + o) % 1
        x = -6 + f * 76 if d > 0 else 70 - f * 76
        top = person(c, x, y, coat, hat, step=tt * (3 + i), face=d, scarf=PAL["YRW"[i]], small=small,
                     bobble=(240, 240, 240) if i else None)  # fmt: skip
        if i == 2:  # a child with a balloon
            line(c, x + d * 2, top, x + d * 3, top - 6, (120, 120, 130))
            disc(c, x + d * 3, top - 8, 2, (230, 50, 60))
    snow(c, p, 24, "mk")


# ---------------------------------------------------------------- ice rink
def skating(c, t):
    L = 12.0
    tt = t % L
    p = tt / L
    sky(c, (3, 5, 24), (18, 28, 70))
    stars(c, p, 16, "sk", 18)
    for wx, h in ((5, 18), (15, 13), (50, 15), (60, 20)):
        pine(c, wx, 30, h, (10, 70, 50), (6, 48, 42), (90, 110, 150))
    snowground(c, 28, 1.5, 0.2)
    # a fence of lights round the rink
    cx, cy, rx, ry = 32, 45, 30, 15
    ellipse(c, cx, cy, rx, ry, (30, 70, 120))
    for i in range(40):
        a = rand("ic", i, 1) * TAU
        r = math.sqrt(rand("ic", i, 2)) * 0.9
        x, y = cx + rx * r * cos(a), cy + ry * r * sin(a)
        hline(c, int(x), int(x) + 1 + i % 3, int(y), (44, 92, 146))
    for i in range(22):
        a = math.pi + math.pi * i / 21
        x, y = int(cx + (rx + 1) * cos(a)), int(cy + (ry + 1) * sin(a)) - 1
        rect(c, x, y - 3, x, y, (70, 50, 40))
        col = PAL["RYGC"[i % 4]]
        on = (i + int(tt * 2)) % 2
        c.put(x, y - 4, col if on else scale(col, 0.3))
    skaters = []
    # one goes round and round
    a = TAU * p * 2
    skaters.append(
        (cx + 24 * cos(a), cy + 3 + 9 * sin(a), -sin(a), (220, 50, 60), (240, 240, 240), (60, 200, 120), 0, False)
    )
    # one does figures of eight
    b = TAU * p * 1 + 2
    skaters.append(
        (cx + 17 * sin(b), cy + 2 + 7 * sin(2 * b), cos(b), (70, 130, 240), (250, 200, 60), (240, 240, 240), 1, False)
    )
    # a pair, hand in hand, the other way
    d = -TAU * p * 1 + 4
    skaters.append(
        (cx + 12 * cos(d), cy + 4 + 5 * sin(d), sin(d), (200, 90, 200), (60, 200, 200), (250, 220, 90), 2, True)
    )
    for i in range(3):  # trails on the ice
        for k in range(1, 9):
            pp = p - k * 0.006
            if i == 0:
                aa = TAU * pp * 2
                x, y = cx + 24 * cos(aa), cy + 3 + 9 * sin(aa)
            elif i == 1:
                aa = TAU * pp + 2
                x, y = cx + 17 * sin(aa), cy + 2 + 7 * sin(2 * aa)
            else:
                aa = -TAU * pp + 4
                x, y = cx + 12 * cos(aa), cy + 4 + 5 * sin(aa)
            c.put(int(x), int(y), mix((120, 170, 220), (30, 70, 120), k / 9))
    # a wobbly beginner who sits down with a bump
    q = tt % 6.0
    wx = 14 + 4 * seg(q, 0, 2.5)
    fell = 2.6 < q < 4.6
    for x, y, dx, coat, hat, scarf, i, pair in sorted(
        skaters + [(wx, 53, 1, (240, 150, 40), (40, 160, 90), (230, 60, 60), 3, False)], key=lambda s: s[1]
    ):
        face = 1 if dx >= 0 else -1
        if i == 3:
            if fell:
                rect(c, int(x) - 1, 50, int(x) + 1, 52, coat)
                rect(c, int(x) + 2, 52, int(x) + 4, 52, (45, 45, 70))
                c.put(int(x) + 5, 52, (20, 20, 28))
                c.put(int(x) + 5, 51, (200, 210, 230))
                rect(c, int(x) - 1, 47, int(x) + 1, 49, SKIN)
                c.put(int(x) + 1, 48, (30, 20, 20))
                rect(c, int(x) - 1, 46, int(x) + 1, 46, hat)
                if q < 3.4:
                    for j in range(3):
                        c.put(int(x) - 3 + j * 3, 43 - j % 2 - int((q - 2.6) * 3), (255, 230, 100))
            else:
                wob = int(round(sin(TAU * q * 2) * (1.2 if q < 2.6 else 0)))
                person(c, x + wob, 53, coat, hat, arms=1 if q < 2.6 or q > 5.2 else 0, step=q * 2 if q < 2.6 else None,
                       scarf=scarf, small=True)  # fmt: skip
            continue
        glide = sin(TAU * p * 12 + i * 2)
        top = person(c, x, y, coat, hat, step=tt * 1.5 + i * 0.3, arms=2 if glide > 0 else 0, face=face, scarf=scarf,
                     bobble=(240, 240, 240))  # fmt: skip
        c.put(int(x) - face * 2, top + 1, scarf)
        c.put(int(x) - face * 3, top + 1 + (1 if glide > 0 else 0), scarf)
        hline(c, int(x) - 2, int(x) + 2, int(y) + 1, (200, 215, 240))
        if pair:
            person(
                c, x - face * 6, y, (240, 120, 60), (230, 60, 90), step=tt * 1.5 + 0.5, arms=2, face=face, small=True
            )
            hline(c, int(x - face * 6) - 2, int(x - face * 6) + 2, int(y) + 1, (200, 215, 240))
            hline(
                c,
                min(int(x) - face * 2, int(x) - face * 4),
                max(int(x) - face * 2, int(x) - face * 4),
                int(y) - 6,
                SKIN,
            )
    snow(c, p, 22, "sk")


# ---------------------------------------------------------------- post to the North Pole
def post(c, t):
    L = 10.0
    tt = t % L
    p = tt / L
    sky(c, (2, 3, 20), (14, 24, 64))
    stars(c, p, 30, "po", 40)
    for x in range(64):
        h = int(44 - 5 * abs(sin(x * 0.11 + 0.5)) - 3 * abs(sin(x * 0.23)))
        rect(c, x, h, x, 54, (24, 34, 78))
        c.put(x, h, (70, 90, 150))
    snowground(c, 54, 1.5, 0.12)
    # the pillar box
    rect(c, 5, 36, 14, 54, (200, 25, 30))
    rect(c, 12, 36, 14, 54, (140, 15, 22))
    rect(c, 4, 34, 15, 36, (220, 40, 40))
    hline(c, 5, 14, 33, SNOW)
    rect(c, 7, 39, 12, 40, (20, 10, 12))
    rect(c, 7, 44, 11, 47, (230, 225, 200))
    rect(c, 4, 53, 15, 54, (40, 20, 24))
    # the pole, sign and waiting elf
    for y in range(22, 55):
        rect(c, 56, y, 58, y, (220, 40, 40) if ((y + 0) // 3) % 2 else (225, 225, 230))
    disc(c, 57, 20, 2, (255, 210, 70))
    rect(c, 30, 24, 55, 32, (120, 80, 40))
    rect(c, 31, 25, 54, 31, (60, 36, 20))
    tiny(c, "N", 33, 26, (240, 230, 200))
    tiny(c, "POLE", 38, 26, (240, 230, 200))
    # the letter
    env = ["WWWWWWW", "WrWWWrW", "WWrRrWW", "WWWrWWW", "WWWWWWW"]
    if tt < 1.4:
        q = tt / 1.4
        kidarm, ex, ey, show = 3, 18 - 6 * ease(q), 44 - 4 * ease(q), q < 0.9
        if show:
            rect(c, int(ex) - 2, int(ey) - 1, int(ex) + 1, int(ey) + 1, (235, 235, 235))
    elif tt < 6.6:
        kidarm = 3 if tt < 3 else 0
        q = seg(tt, 1.8, 6.6)
        if tt > 1.8:
            ex = 9 + 36 * q
            ey = 30 - 4 * q - 22 * sin(math.pi * q) + sin(TAU * tt * 2) * 1.2
            flap = int(tt * 8) % 2
            for dx in (-1, 1):
                wx = int(ex) + (3 if dx > 0 else -4)
                line(c, wx, int(ey) + 1, wx + dx * 3, int(ey) - 2 + flap * 4, (150, 200, 255))
                line(c, wx, int(ey) + 2, wx + dx * 2, int(ey) - 1 + flap * 4, (150, 200, 255))
            for i in range(8):
                qq = q - 0.012 * (i + 1)
                if qq > 0 and rand("pt", i, int(tt * 8)) < 0.7:
                    c.put(
                        int(9 + 36 * qq),
                        int(30 - 4 * qq - 22 * sin(math.pi * qq)) + 3,
                        scale((255, 220, 110), 1 - i / 9),
                    )
            sprite(c, env, ex - 3, ey - 2, dict(PAL, W=(225, 225, 230)))
    else:
        kidarm = 0
    wave = tt > 1.4 and tt < 3
    person(
        c,
        21,
        54,
        (70, 150, 230),
        (230, 60, 60),
        arms=kidarm if not wave or int(tt * 4) % 2 else 1,
        face=-1 if tt < 1.6 else 1,
        scarf=(250, 210, 70),
        small=True,
        bobble=(240, 240, 240),
    )
    # elf
    caught = tt >= 6.6
    jump = int(abs(sin(TAU * (tt - 6.6) * 1.25)) * 4) if 6.6 <= tt < 8.6 else 0
    top = person(
        c,
        46,
        54 - jump,
        (30, 160, 70),
        (30, 160, 70),
        arms=1 if 5.2 < tt < 8.6 else 0,
        face=-1 if tt < 8.6 else 1,
        legs=(200, 40, 40),
        bobble=(255, 210, 70),
    )
    if caught and tt < 8.6:
        sprite(c, env, 43, top - 8, dict(PAL, W=(225, 225, 230)))
        for i in range(5):
            a = i * 1.3 + tt * 4
            c.put(int(46 + cos(a) * 7), int(top - 6 + sin(a) * 5), (255, 230, 120))
    elif 8.6 <= tt < 9.4:
        q = (tt - 8.6) / 0.8
        rect(
            c,
            int(47 + 4 * q),
            int(top - 3 + 6 * q * q),
            int(47 + 4 * q) + 3,
            int(top - 3 + 6 * q * q) + 2,
            (225, 225, 230),
        )
    # sack of post
    ellipse(c, 52, 50, 3, 4, (140, 95, 50))
    rect(c, 51, 45, 53, 46, (230, 230, 235))
    c.put(52, 46, (220, 40, 40))
    snow(c, p, 18, "po")


# ---------------------------------------------------------------- snow globe
def snow_globe(c, t):
    L = 10.0
    tt = t % L
    p = tt / L
    vgradient(c, (26, 10, 22), (14, 6, 16))
    for i in range(10):
        tw = 0.5 + 0.5 * sin(TAU * (p * 2 + i * 0.37))
        c.put(int(rand("gb", i, 1) * 64), int(rand("gb", i, 2) * 64), scale((255, 200, 120), 0.2 + 0.3 * tw))
    shake = sin(TAU * tt * 2.5) * 3 * (1 - seg(tt, 0.8, 1.4)) if tt < 1.4 else 0
    ox = int(round(shake))
    cx, cy, r = 32 + ox, 27, 24
    oy = -int(abs(shake) * 0.7)
    cy += oy
    disc(c, cx, cy, r, (10, 22, 60))
    for dy in range(8, r + 1):  # snowy floor of the globe
        w = int(math.sqrt(r * r - dy * dy))
        rect(c, cx - w, cy + dy + 6, cx + w, cy + dy + 6, SNOW_D if dy > 8 else SNOW)
    # the little world inside
    gy = cy + 14
    pine(c, cx - 14, gy, 15, snowc=(190, 205, 235))
    pine(c, cx + 17, gy - 1, 10, snowc=(190, 205, 235))
    for i in range(5):
        if rand("gl", i, int(tt * 3)) < 0.6:
            c.put(cx - 14 + (i * 3) % 5 - 2, gy - 4 - i * 2, PAL["RYCPO"[i]])
    rect(c, cx + 9, gy - 5, cx + 14, gy, (70, 110, 170))
    tri(c, cx + 11, gy - 9, 4, 4, (60, 40, 50))
    hline(c, cx + 8, cx + 15, gy - 5, SNOW)
    rect(c, cx + 11, gy - 3, cx + 12, gy - 2, (255, 200, 80) if int(tt * 2) % 5 else (120, 90, 40))
    rect(c, cx + 5, gy - 16, cx + 6, gy - 11, (90, 50, 40))
    for i in range(3):
        f = (p * 5 + i / 3) % 1
        c.put(int(cx + 5 + sin(f * 6 + i) * 1.5 + f * 2), int(gy - 17 - f * 7), scale((150, 160, 190), 1 - f))
    wq = (p * 2) % 1
    wx = cx - 9 + int(16 * (wq * 2 if wq < 0.5 else 2 - wq * 2))
    wb = int(tt * 5) % 2
    rect(c, wx, gy - 2 - wb, wx, gy - wb, (230, 60, 60))
    c.put(wx, gy - 3 - wb, SKIN)
    c.put(wx, gy - 4 - wb, (60, 200, 110))
    disc(c, cx - 7, gy + 2, 1.5, (215, 222, 240))
    c.put(cx - 7, gy - 1, (215, 222, 240))
    c.put(cx - 7, gy - 2, (30, 30, 40))
    rect(c, cx - 4, gy - 8, cx + 6, gy, (170, 60, 50))
    tri(c, cx + 1, gy - 14, 6, 8, (90, 50, 40))
    for i in range(6):
        k = int(8 * (i + 1) / 6)
        c.put(cx + 1 - k, gy - 14 + i, SNOW)
        c.put(cx + 1 + k, gy - 14 + i, SNOW)
    rect(c, cx - 2, gy - 6, cx, gy - 4, (255, 200, 80))
    rect(c, cx + 3, gy - 5, cx + 4, gy, (90, 50, 30))
    glow(c, cx - 1, gy - 5, 5, (255, 180, 60), 0.4)
    # flakes: thrown up by the shake, then settle
    for i in range(70):
        a, b, d, e = rand("gf", i, 1), rand("gf", i, 2), rand("gf", i, 3), rand("gf", i, 4)
        hmax = 14 + b * 30
        up = ease(seg(tt, 0.1, 1.3))
        fall = seg(tt, 1.3, 1.3 + 3.5 + d * 5.0)
        hgt = hmax * up * (1 - fall) if tt >= 1.3 else hmax * up
        x = cx + (a * 2 - 1) * 22 + sin(tt * (1 + e * 2) + i) * 5 * (1 - fall) * up
        y = cy + 15 - hgt
        if hgt > 0.8 and (x - cx) ** 2 + (y - cy) ** 2 < (r - 2) ** 2:
            c.put(int(x), int(y), scale((230, 235, 250), 0.6 + 0.4 * e))
    ring(c, cx, cy, r, (120, 150, 200), 160)
    for i in range(12):
        a = -2.6 + i * 0.05
        c.put(int(cx + (r - 3) * cos(a)), int(cy + (r - 3) * sin(a)), (220, 235, 255))
    c.put(cx - 14, cy - 12, (220, 235, 255))
    # the base
    for i in range(10):
        w = 17 + i // 2
        y = 51 + i + oy // 2
        rect(c, cx - w, y, cx + w, y, (140, 88, 44) if i % 4 else (105, 64, 30))
        rect(c, cx + w - 4, y, cx + w, y, (96, 58, 28))
    rect(c, cx - 10, 53 + oy // 2, cx + 10, 59 + oy // 2, (230, 185, 70))
    tiny(c, "NOEL", cx, 54 + oy // 2, (90, 40, 20), "center")


# ---------------------------------------------------------------- gingerbread dance
GINGER = (
    ["...TTT...", "..TTTTT..", "..TKTKT..", "..TTTTT..", "...TWT...", "WTTTTTTTW", "TTTTRTTTT", "...TTT...",
     "...TGT...", "..TTTTT..", "..TT.TT..", ".WTT.TTW."],
    ["...TTT...", "..TTTTT..", "W.TKTKT.W", "T.TTTTT.T", "TT.TWT.TT", ".TTTTTTT.", "...TRT...", "...TTT...",
     "...TGT...", "..TTTTT..", ".TTT.TTT.", "WTT...TTW"],
)  # fmt: skip


def gingerbread(c, t):
    L = 10.0
    tt = (t + 0.9) % L
    p = tt / L
    front = 9 + 46 * seg(tt, 0.6, 5.2)
    vgradient(c, (30, 10, 40), (50, 20, 50))
    stars(c, p, 16, "gb", 20, (255, 200, 230))
    rect(c, 0, 55, 63, 63, (120, 110, 150))
    for x in range(64):
        c.put(x, 55 + (1 if (x // 3) % 2 else 0), (190, 190, 215))
        c.put(x, 54 if (x // 3) % 2 == 0 else 55, (190, 190, 215))
    G, Gd = (175, 105, 45), (120, 68, 28)
    # the house
    rect(c, 16, 28, 46, 55, G)
    for i in range(16):
        w = int(19 * (i + 1) / 16)
        rect(c, 31 - w, 13 + i, 31 + w, 13 + i, Gd)
        for x in range(31 - w, 31 + w + 1):
            if (i % 4 == 3) and (x % 4 < 2) and x < front:
                c.put(x, 13 + i, (235, 235, 240))
        if 31 - w < front:
            c.put(31 - w, 13 + i, (235, 235, 240))
        if 31 + w < front:
            c.put(31 + w, 13 + i, (235, 235, 240))
    for x in range(11, 52):
        if x < front:
            c.put(x, 28 + (1 if (x // 2) % 2 else 0), (235, 235, 240))
            c.put(x, 29 if (x // 2) % 3 == 0 else 28, (235, 235, 240))
    rect(c, 27, 41, 35, 55, (110, 50, 30))
    for x, y in ((27, 40), (28, 39), (29, 38), (30, 38), (31, 38), (32, 38), (33, 38), (34, 39), (35, 40)):
        c.put(x, y, (235, 235, 240))
    c.put(34, 48, (255, 215, 80))
    for wx in (19, 39):
        rect(c, wx, 34, wx + 4, 39, (255, 200, 80))
        rect(c, wx + 2, 34, wx + 2, 39, G)
        hline(c, wx, wx + 4, 36, G)
        glow(c, wx + 2, 36, 5, (255, 180, 60), 0.3)
    for i, x in enumerate(range(18, 46, 5)):
        if x > front:
            continue
        tw = (i + int(tt * 3)) % 3 == 0
        col = PAL["RGYPC"[i % 5]]
        rect(c, x, 31, x + 1, 32, mix(col, (255, 255, 255), 0.5) if tw else col)
    disc(c, 31, 20, 2, (230, 60, 80))
    c.put(31, 20, (245, 245, 245))
    rect(c, 39, 9, 42, 18, Gd)
    hline(c, 38, 43, 9, (235, 235, 240))
    for i in range(3):  # heart-shaped smoke
        f = (p * 2 + i / 3) % 1
        hx, hy = int(41 + sin(f * 6 + i) * 3), int(7 - f * 12)
        col = scale((255, 120, 170), 1 - f)
        for dx, dy in ((-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, 2)):
            c.put(hx + dx, hy + dy, col)
    if 0.3 < tt < 5.6:  # the piping bag
        fx = int(front)
        fy = 27 - int(abs(sin(tt * 6)) * 2) - (int(14 - abs(fx - 31) * 0.75) if 12 < fx < 50 and int(tt * 3) % 2 else 0)
        for k in range(7):
            rect(
                c,
                fx - k // 2 + k,
                fy - 1 - k,
                fx + k // 2 + k + 1,
                fy - 1 - k,
                (240, 240, 245) if k < 6 else (200, 60, 90),
            )
        c.put(fx, fy, (190, 190, 200))
    # candy-cane posts
    for x in (3, 58):
        for y in range(30, 56):
            rect(c, x, y, x + 1, y, (220, 40, 50) if ((y + x) // 2) % 2 else (235, 235, 240))
        d = 1 if x < 30 else -1
        for k, (dx, dy) in enumerate(((0, -1), (d, -2), (2 * d, -2), (3 * d, -1), (3 * d, 0))):
            rect(c, x + dx, 30 + dy, x + dx + 1, 30 + dy, (220, 40, 50) if k % 2 else (235, 235, 240))
    # the dancers
    beat = tt * 2
    pal = dict(PAL, T=(205, 130, 60))
    for i, x in enumerate((9, 46)):
        fr = (int(beat) + i) % 2
        hop = int(abs(sin(math.pi * beat + i * 0.0)) * 3)
        slide = int(round(sin(TAU * p * 2 + i * math.pi) * 2))
        sprite(c, GINGER[fr], x + slide, 43 - hop, pal, flip=bool(i))
        hline(c, x + slide + 2, x + slide + 6, 56, (90, 85, 125))
    for i in range(6):
        f = (p * 4 + i / 6) % 1
        col = PAL["RYGCPV"[i]]
        c.put(int(6 + i * 10 + sin(f * 5 + i) * 2), int(f * 30 - 2), scale(col, 0.9 - 0.5 * f))
    edge_fade(c, tt, L, 0.45)


# ---------------------------------------------------------------- church bells
def church_bells(c, t):
    L = 8.0
    tt = t % L
    p = tt / L
    sky(c, (3, 4, 22), (20, 22, 62))
    stars(c, p, 26, "cb", 44)
    snowground(c, 55, 1.5, 0.14)
    stone, dark = (64, 62, 86), (44, 42, 64)
    rect(c, 10, 38, 53, 55, stone)
    for y in range(41, 55, 4):
        for x in range(10 + (y % 8), 54, 8):
            hline(c, x, x + 2, y, dark)
    for i in range(8):  # nave roof with snow
        rect(c, 8 + i, 37 - i, 55 - i, 37 - i, (90, 100, 150) if i == 7 else dark)
    hline(c, 15, 48, 30, SNOW)
    rect(c, 25, 12, 38, 55, stone)
    rect(c, 36, 12, 38, 55, dark)
    tri(c, 31, 0, 12, 8, dark)
    for i in range(12):
        c.put(31 - int(8 * (i + 1) / 12), i, SNOW)
    rect(c, 31, 0, 31, 3, (255, 210, 80))
    hline(c, 30, 32, 1, (255, 210, 80))
    # belfry and the swinging bell
    rect(c, 27, 15, 36, 26, (12, 10, 20))
    hline(c, 28, 35, 14, (12, 10, 20))
    ang = 0.7 * sin(TAU * tt)
    for i in range(15):
        d = 1 + i * 0.5
        w = 1.2 + d * 0.5 + (1.2 if i > 12 else 0)
        for j in range(int(-w * 2), int(w * 2) + 1):
            u = j / 2.0
            c.put(int(round(31.5 + d * sin(ang) + u * cos(ang))), int(round(15 + d * cos(ang) - u * sin(ang))),
                  (255, 205, 70) if u < w * 0.3 else (200, 140, 40))  # fmt: skip
    ca = 0.7 * sin(TAU * tt - 1.0) * 1.4
    c.put(int(round(31.5 + 8 * sin(ca))), int(round(15 + 9 * cos(ca))), (255, 245, 190))
    for k in range(3):  # the sound
        f = ((tt * 2) % 1 + k) / 3
        r = 6 + f * 16
        for i in range(-5, 6):
            for d in (-1, 1):
                a = i * 0.11
                x, y = 31.5 + d * r * cos(a), 20 + r * sin(a) - 0
                if not 24 < x < 39:
                    add(c, int(x), int(y), (255, 220, 120), 0.7 * (1 - f))
    # rose window, door and clock
    disc(c, 31, 34, 3, (20, 20, 30))
    for i in range(8):
        a = TAU * i / 8 + TAU * p
        c.put(int(round(31 + 2 * cos(a))), int(round(34 + 2 * sin(a))), PAL["RYUGPCOV"[i]])
    c.put(31, 34, (255, 240, 180))
    glow(c, 31, 34, 6, (255, 150, 200), 0.25)
    rect(c, 28, 46, 34, 55, (255, 190, 80))
    hline(c, 29, 33, 45, (255, 190, 80))
    rect(c, 31, 45, 31, 55, (150, 90, 40))
    glow(c, 31, 52, 10, (255, 180, 60), 0.3)
    for x in (14, 20, 43, 49):
        rect(c, x, 43, x + 1, 49, PAL["UYRG"[(x // 3) % 4]])
        c.put(x, 42, PAL["YRGU"[(x // 3) % 4]])
        c.put(x + 1, 42, PAL["YRGU"[(x // 3) % 4]])
    # the congregation arriving with lanterns
    for i in range(4):
        f = (p * 1 + i / 4) % 1
        d = 1 if i % 2 == 0 else -1
        x = (-4 + f * 34) if d > 0 else (67 - f * 34)
        if f < 0.97:
            top = person(c, x, 58 + i % 2, PAL["RUGV"[i]], PAL["YWRY"[i]], step=tt * 3 + i, face=d, small=i == 3,
                         scarf=PAL["WYWR"[i]])  # fmt: skip
            c.put(int(x) + d * 3, top + 2, (255, 220, 100))
            add(c, int(x) + d * 3, top + 3, (255, 200, 80), 0.5)
            add(c, int(x) + d * 4, top + 2, (255, 200, 80), 0.5)
    snow(c, p, 26, "cb")


# ---------------------------------------------------------------- snowball fight
def snowball_fight(c, t):
    L = 8.0
    tt = t % L
    p = tt / L
    sky(c, (5, 8, 32), (30, 44, 96))
    stars(c, p, 12, "sf", 20)
    for wx, h in ((4, 16), (29, 20), (36, 13), (60, 18)):
        pine(c, wx, 44, h, (10, 66, 50), (6, 46, 42), (90, 110, 150))
    snowground(c, 46, 1.2, 0.2)
    G = 56
    # throws: (launch time, from x, from y, to x, to y, arc height)
    throws = ((0.6, 17, 38, 48, 46, 14), (1.7, 47, 38, 2, 30, 10), (2.9, 11, 38, 45, 51, 16), (3.9, 53, 38, 13, 41, 12),
              (5.2, 17, 38, 50, 41, 9), (6.6, 47, 38, 28, 54, 12), (7.0, 11, 38, 70, 30, 12))  # fmt: skip
    dur = 0.9

    def thrower(i, x, coat, hat, face, times, hit_times, duck_times):
        state = "stand"
        for ht in hit_times:
            if 0 <= tt - ht < 1.1:
                state = "hit"
        for dt in duck_times:
            if -0.35 <= tt - dt < 0.5:
                state = "duck"
        arm = 0
        for th in times:
            if -0.45 <= tt - th < 0:
                arm = 3
            elif 0 <= tt - th < 0.3:
                arm = 2
        y = G - 4
        if state == "duck":
            y += 6
        if state == "hit":
            q = tt - [h for h in hit_times if 0 <= tt - h < 1.1][0]
            person(
                c,
                x - face * int(min(3, q * 12)),
                y + int(min(4, q * 10)),
                coat,
                hat,
                arms=1,
                face=face,
                bobble=(240, 240, 240),
            )
            for k in range(7):
                a = k * 0.9
                c.put(int(x + cos(a) * (2 + q * 9)), int(y - 9 + sin(a) * (2 + q * 7) + q * q * 8), (235, 240, 255))
            if q > 0.3:
                for k in range(3):
                    c.put(x - 3 + k * 3, y - 16 - (k % 2), (255, 230, 90))
        else:
            top = person(c, x, y, coat, hat, arms=arm, face=face, bobble=(240, 240, 240), scarf=(250, 220, 90))
            if arm == 3:
                rect(c, x + face * 3, top - 4, x + face * 4, top - 3, (235, 240, 255))

    thrower(0, 14, (220, 50, 50), (60, 200, 110), 1, (0.6, 5.2), (4.7,), (2.5,))
    thrower(1, 8, (240, 150, 40), (70, 130, 240), 1, (2.9, 7.0), (), (2.4, 4.6))
    thrower(2, 50, (70, 130, 240), (230, 60, 150), -1, (1.7, 6.6), (6.0,), (1.3,))
    thrower(3, 56, (150, 80, 220), (250, 200, 60), -1, (3.9,), (), (1.2, 5.8))
    # the forts
    for x0, flag in ((2, (230, 40, 50)), (44, (60, 120, 240))):
        for i in range(18):
            h = 6 + (1 if (i // 3) % 2 == 0 else -1) - (2 if i in (0, 17) else 0)
            rect(c, x0 + i, G - h, x0 + i, G, (175, 190, 225))
            c.put(x0 + i, G - h, (225, 232, 250))
            for y in range(G - h + 3, G, 3):
                if (i + y) % 6 == 0:
                    c.put(x0 + i, y, (120, 135, 185))
        px = x0 + (1 if x0 < 30 else 16)
        rect(c, px, G - 22, px, G - 6, (120, 80, 40))
        wv = int(tt * 4) % 2
        rect(c, px + 1, G - 22 + wv, px + 5, G - 19 + wv, flag)
    snowground(c, G, 0.8, 0.3, 1)
    for x in (22, 25, 28):  # ammunition
        c.put(x + 12, G - 1, (235, 240, 255))
    # snowballs in flight and their splats
    for t0, x0, y0, x1, y1, hgt in throws:
        q = (tt - t0) / dur
        if 0 <= q < 1:
            x = x0 + (x1 - x0) * q
            y = y0 + (y1 - y0) * q - hgt * sin(math.pi * q)
            disc(c, x, y, 1.5, (240, 244, 255))
            c.put(int(x - (x1 - x0) * 0.05), int(y) + 1, (140, 160, 210))
            c.put(int(x - (x1 - x0) * 0.08), int(y + hgt * 0.1), (90, 110, 170))
        elif 1 <= q < 1.6 and 0 <= x1 < 64:
            f = (q - 1) / 0.6
            for k in range(8):
                a = k * TAU / 8
                c.put(
                    int(x1 + cos(a) * (1 + f * 6)),
                    int(y1 + sin(a) * (1 + f * 5) + f * f * 4),
                    scale((235, 240, 255), 1 - f * 0.6),
                )
    # a dog bounding about between the forts
    dq = (p * 2) % 1
    dxp = 24 + 16 * (dq * 2 if dq < 0.5 else 2 - dq * 2)
    df = 1 if dq < 0.5 else -1
    hop = int(abs(sin(TAU * tt * 2)) * 3)
    X, Y = int(dxp), G - 1 - hop
    rect(c, X - 3, Y - 3, X + 3, Y - 1, (170, 110, 60))
    rect(c, X + df * 3, Y - 6, X + df * 5, Y - 3, (170, 110, 60))
    c.put(X + df * 6, Y - 4, (30, 20, 20))
    c.put(X + df * 3, Y - 7, (110, 70, 40))
    c.put(X + df * 4, Y - 5, (20, 15, 15))
    c.put(X - df * 4, Y - 4 - int(tt * 8) % 2, (170, 110, 60))
    c.put(X - 3, Y + (0 if hop else 0), (110, 70, 40))
    c.put(X + 3, Y, (110, 70, 40))
    snow(c, p, 20, "sf")


# ---------------------------------------------------------------- robin
def robin(c, t):
    L = 8.0
    tt = t % L
    p = tt / L
    vgradient(c, (6, 22, 36), (10, 34, 44))
    disc(c, 50, 12, 7, (200, 195, 150))
    disc(c, 47, 10, 6, (7, 23, 37))
    stars(c, p, 12, "rb", 30)
    # branch with snow, holly and berries
    for x in range(64):
        y = 47 + int(3 * sin(x * 0.05 + 0.5))
        rect(c, x, y, x, y + 3, (95, 60, 34))
        c.put(x, y + 3, (60, 38, 22))
        if (x * 5) % 13 < 9:
            rect(c, x, y - 1 - (1 if (x * 3) % 7 < 2 else 0), x, y, (190, 205, 235))
    for hx, hy, d in ((6, 53, 1), (55, 54, -1)):
        for k in range(6):
            w = (1, 2, 3, 3, 2, 1)[k]
            rect(
                c,
                hx + d * k * 1 - w // 2,
                hy + k,
                hx + d * k + w // 2 + 1,
                hy + k,
                (16, 120, 55) if k % 2 else (10, 90, 44),
            )
        for bx, by in ((0, -1), (2, 0), (1, 1)):
            rect(c, hx - d * 2 + bx, hy - 1 + by, hx - d * 2 + bx, hy - 1 + by, (230, 35, 45))
    # robin timeline: hop right, sing, hop back, look about
    x, hopy = 24.0, 0.0
    if 1.5 <= tt < 2.1:
        q = (tt - 1.5) / 0.6
        x, hopy = 24 + 12 * q, 6 * sin(math.pi * q)
    elif 2.1 <= tt < 5.4:
        x = 36
    elif 5.4 <= tt < 6.0:
        q = (tt - 5.4) / 0.6
        x, hopy = 36 - 12 * q, 6 * sin(math.pi * q)
    sing = 2.5 < tt < 5.2
    face = -1 if 6.6 < tt < 7.4 else 1
    puff = 1 if sing and int(tt * 4) % 2 else 0
    X = int(x)
    by = 46 + int(3 * sin(X * 0.05 + 0.5)) - int(hopy)
    Y = by - 10
    brown, dk = (135, 95, 60), (90, 62, 40)
    # legs
    if hopy < 1:
        line(c, X - 2, Y + 7, X - 2, by, (200, 140, 60))
        line(c, X + 2, Y + 7, X + 2, by, (200, 140, 60))
        c.put(X - 1, by, (200, 140, 60))
        c.put(X + 3, by, (200, 140, 60))
    else:
        c.put(X - 2, Y + 8, (200, 140, 60))
        c.put(X + 2, Y + 8, (200, 140, 60))
    # tail
    for k in range(6):
        rect(
            c,
            X - face * (8 + k),
            Y + 1 + k // 2 - (1 if sing else 0),
            X - face * (8 + k),
            Y + 3 + k // 2 - (1 if sing else 0),
            dk,
        )
    ellipse(c, X, Y, 8 + puff * 0.6, 7 + puff * 0.5, brown)
    ellipse(c, X + face * 2, Y + 2, 6, 5.5, (190, 190, 200))
    ellipse(c, X + face * 3, Y - 1, 5.5, 4.5 + puff * 0.5, (240, 95, 30))
    hx, hy = X + face * 4, Y - 9 + (1 if not sing and int(tt * 2) % 4 == 0 else 0)
    disc(c, hx, hy, 5, brown)
    ellipse(c, hx + face * 2, hy + 2, 3.5, 3, (240, 95, 30))
    ellipse(c, X - face * 4, Y + 1, 4, 3.5, dk)
    hline(c, X - face * 6 - 1, X - face * 6 + 1, Y + 3, (60, 42, 28))
    blink = 0.2 < tt % 3.1 < 0.35
    if not blink:
        rect(c, hx + face * 1, hy - 2, hx + face * 2, hy - 1, (15, 12, 12))
        c.put(hx + face * 2, hy - 2, (255, 255, 255))
    else:
        hline(c, hx + min(face, 2 * face), hx + max(face, 2 * face), hy - 1, (15, 12, 12))
    bx = hx + face * 5
    op = sing and int(tt * 6) % 2 == 0
    c.put(bx, hy, (250, 190, 60))
    c.put(bx + face, hy - (1 if op else 0), (250, 190, 60))
    if op:
        c.put(bx + face, hy + 1, (200, 140, 40))
    else:
        c.put(bx + face * 2, hy, (250, 190, 60))
    if sing:
        for i in range(4):
            f = ((tt - 2.5) * 0.5 + i / 4) % 1
            col = scale(((255, 220, 90), (255, 140, 160), (140, 220, 255), (160, 255, 160))[i], sin(math.pi * f) ** 0.5)
            c.glyph(NOTE, int(bx + 3 + f * 14 + sin(f * 7 + i) * 2), int(hy - 4 - f * 22), col)
    snow(c, p, 26, "rb")


# ---------------------------------------------------------------- Santa stuck in the chimney
def santa_stuck(c, t):
    L = 10.0
    tt = t % L
    p = tt / L
    sky(c, (3, 4, 22), (18, 24, 66))
    stars(c, p, 22, "st", 40)
    disc(c, 9, 9, 5, (220, 210, 150))
    # roof
    for x in range(64):
        y = 52 + abs(x - 31) // 6
        rect(c, x, y, x, 63, (70, 24, 28))
        rect(c, x, y - 2, x, y, SNOW if (x * 3) % 7 else SNOW_D)
    tug = 5.2 <= tt < 8.2
    pullq = seg(tt, 5.6, 7.6) if tug else 0
    slip = seg(tt, 7.6, 7.8)
    rise = 4 * ease(pullq) * (1 - slip)
    wr = 3.0 <= tt < 4.6
    shake = int(round(sin(tt * 30))) if wr or (tug and pullq > 0.2 and slip == 0) else 0
    # legs kicking out of the pot
    top = 30
    hy = top - 1 - rise
    for sgn, ph in ((-1, 0.0), (1, math.pi)):
        k = sin(TAU * tt * (2.5 if wr else 1.25) + ph)
        if tug and sgn > 0:
            a = 0.55
            ln = 15
        else:
            a = sgn * 0.35 + 0.45 * k
            ln = 14
        hx = 31.5 + sgn * 4 + shake
        kx, ky = hx + 7 * sin(a), hy - 7 * cos(a)
        a2 = a + (0.5 * max(0, k) * sgn if not (tug and sgn > 0) else 0)
        fx, fy = kx + (ln - 7) * sin(a2), ky - (ln - 7) * cos(a2)
        for dx in (-1, 0, 1, 2):
            line(c, hx + dx, hy, kx + dx, ky, (215, 30, 35))
            line(c, kx + dx, ky, fx + dx, fy, (215, 30, 35) if dx < 2 else (150, 18, 24))
        bxn, byn = sin(a2), -cos(a2)
        for i in range(-1, 5):
            col = (240, 240, 245) if i < 1 else (20, 20, 26)
            for dx in (-2, -1, 0, 1, 2, 3):
                c.put(int(round(fx + bxn * i + dx)), int(round(fy + byn * i)), col)
        rect(c, int(round(fx + bxn * 4)) + (0 if a2 > 0 else -4), int(round(fy + byn * 4)) - 1,
             int(round(fx + bxn * 4)) + (5 if a2 > 0 else 1), int(round(fy + byn * 4)), (20, 20, 26))  # fmt: skip
        if sgn > 0:
            boot = (fx + bxn * 4 + 4, fy + byn * 4)
    ellipse(c, 31.5 + shake, hy + 1, 9, 4, (215, 30, 35))
    rect(c, 22 + shake, int(hy) + 2, 41 + shake, int(hy) + 4, (240, 240, 245))
    # the chimney pot in front
    rect(c, 20, top, 43, 55, (150, 62, 40))
    for y in range(top, 56, 4):
        hline(c, 20, 43, y, (95, 38, 28))
        for x in range(20 + (y // 4 % 2) * 4, 44, 8):
            rect(c, x, y, x, y + 3, (95, 38, 28))
    rect(c, 18, top - 2, 45, top + 1, (180, 90, 58))
    hline(c, 18, 45, top - 2, SNOW)
    rect(c, 22, top - 2, 41, top - 2, (20, 10, 10))
    ellipse(c, 31.5 + shake, hy + 2, 9, 2, (240, 240, 245))
    # soot puffs when he wriggles or slips back
    for t0 in (3.0, 7.6):
        q = (tt - t0) / 1.4
        if 0 <= q < 1:
            for k in range(8):
                a = k * 0.8 + 0.3
                disc(
                    c,
                    31 + cos(a) * (10 + q * 9),
                    top - 2 - abs(sin(a)) * q * 10 - q * 4,
                    1.5 * (1 - q) + 0.5,
                    scale((95, 90, 100), 1 - q),
                )
    if wr:
        tiny(c, "HELP!", 3, 22 - int((tt - 3) * 3), (255, 225, 120))
    elif 7.7 < tt < 9.2:
        tiny(c, "OOF", 5, 22 - int((tt - 7.7) * 3), (255, 225, 120))
    # the sack and a spilt present
    ellipse(c, 8, 47, 5, 5, (140, 95, 50))
    rect(c, 6, 40, 9, 42, (110, 72, 36))
    rect(c, 13, 47, 17, 51, (60, 120, 230))
    rect(c, 15, 47, 15, 51, (255, 215, 90))
    # a reindeer, peering in, then lending its teeth
    rx = 63 - 14 * ease(seg(tt, 4.4, 5.4)) + 14 * ease(seg(tt, 8.6, 9.6)) + (0 if tt > 4.4 else 14 if tt > 0 else 0)
    if tt <= 4.4:
        rx = 77 - 9 * ease(seg(tt, 0.8, 1.6)) + 9 * ease(seg(tt, 2.4, 3.0))
    ry = 20
    if tug:
        rx, ry = boot[0] + 3, boot[1] - 1
    RX, RY = int(rx), int(ry)
    body = (165, 105, 50)
    for k in range(9):
        line(c, RX + 4, RY + 1 + k, 66, RY + 12 + k, body)
    ellipse(c, RX + 4, RY, 5, 4, body)
    rect(c, RX - 4, RY, RX + 2, RY + 3, body)
    rect(c, RX - 5, RY + 1, RX - 4, RY + 2, (30, 20, 20))
    c.put(RX + 2, RY - 1, (20, 15, 15))
    if int(tt * 1.5) % 5 == 0 and not tug:
        c.put(RX + 2, RY - 1, (120, 76, 36))
    for dx in (0, 3):
        line(c, RX + 5 + dx, RY - 4, RX + 7 + dx, RY - 11, (215, 180, 110))
        line(c, RX + 6 + dx, RY - 7, RX + 3 + dx, RY - 10, (215, 180, 110))
        line(c, RX + 7 + dx, RY - 9, RX + 10 + dx, RY - 12, (215, 180, 110))
    c.put(RX + 8, RY - 3, (120, 76, 36))
    rect(c, RX + 5, RY + 5, RX + 12, RY + 6, (220, 30, 40))
    c.put(RX + 7, RY + 7, (255, 215, 70))
    snow(c, p, 22, "st")


SCENES = {  # name -> (seconds per loop, render(canvas, t))
    "sleigh_moon": (16, sleigh_moon),
    "chimney": (12, chimney),
    "tree_felling": (12, tree_felling),
    "carols": (8, carols),
    "reindeer_run": (8, reindeer_run),
    "snowman": (14, snowman),
    "nativity": (12, nativity),
    "market": (10, market),
    "skating": (12, skating),
    "post": (10, post),
    "snow_globe": (10, snow_globe),
    "snowball_fight": (8, snowball_fight),
    "robin": (8, robin),
    "santa_stuck": (10, santa_stuck),
    "church_bells": (8, church_bells),
    "gingerbread": (10, gingerbread),
}
