"""Big kawaii icons: one large outlined Christmas thing each, gently animated."""

import math

from ...utils.canvas import TextCanvas, scale
from ...utils.draw import TAU, add, disc, ellipse, glow, hline, line, mix, rect, vgradient
from ...utils.noise import rand
from .gfx import PAL, SKIN, cos, sin

OUT = (26, 12, 22)


RED, REDD = (228, 40, 50), (170, 22, 38)


WHT, WHTD = (240, 240, 244), (190, 196, 215)


GRN, GRND = (40, 170, 80), (22, 120, 60)


GOLD, GOLDD = (255, 205, 70), (215, 150, 40)


PINK = (255, 140, 150)


def layer():
    lay = TextCanvas(64, 64)
    lay.px = [None] * 4096
    return lay


def stamp(c, lay, dx=0, dy=0, shear=0.0, pivot=60, outline=OUT):
    """Draw a layer with a dark outline round it; `shear` leans it about row `pivot` (for swings and wobbles)."""
    pts = {}
    for i, col in enumerate(lay.px):
        if col is not None:
            y = i >> 6
            pts[((i & 63) + dx + int(round(shear * (y - pivot))), y + dy)] = col
    put = c.put
    if outline:
        for x, y in pts:
            for nx, ny in (
                (x - 1, y),
                (x + 1, y),
                (x, y - 1),
                (x, y + 1),
                (x - 1, y - 1),
                (x + 1, y - 1),
                (x - 1, y + 1),
                (x + 1, y + 1),
            ):
                if (nx, ny) not in pts:
                    put(nx, ny, outline)
    for (x, y), col in pts.items():
        put(x, y, col)


def backdrop(c, p, top, bot, seed, snowy=True):
    vgradient(c, top, bot)
    for i in range(22):
        a, b, d = rand(seed, i, 1), rand(seed, i, 2), rand(seed, i, 3)
        if snowy:
            f = (p * (1 + i % 2) + b) % 1
            c.put(int(a * 64 + sin(TAU * (p + d)) * 2) % 64, int(f * 66) - 1, scale((200, 215, 245), 0.3 + 0.5 * d))
        else:
            tw = 0.5 + 0.5 * sin(TAU * (p * (1 + i % 3) + d))
            c.put(int(a * 64), int(b * 64), scale((255, 220, 150), 0.1 + 0.5 * tw * tw))


def eyes(c, cx, y, gap, blink=False, col=OUT):
    """Happy closed-arc eyes; `blink` opens them wide for a moment."""
    for d in (-1, 1):
        x = cx + d * gap
        if blink:
            rect(c, x - 1, y - 2, x + 1, y, col)
            c.put(x - 1, y - 2, (255, 255, 255))
        else:
            hline(c, x - 1, x + 1, y - 2, col)
            c.put(x - 2, y - 1, col)
            c.put(x + 2, y - 1, col)
            c.put(x - 2, y, col)
            c.put(x + 2, y, col)


def smile(c, cx, y, col=OUT, w=2):
    hline(c, cx - w + 1, cx + w - 1, y + 1, col)
    c.put(cx - w, y, col)
    c.put(cx + w, y, col)


def cheeks(c, cx, y, gap, col=PINK):
    for d in (-1, 1):
        rect(c, cx + d * gap - 1, y, cx + d * gap + 1, y + 1, col)


def is_blink(tt, period=3.0, at=1.2, d=0.22):
    return at < tt % period < at + d


# ---------------------------------------------------------------- Santa
def icon_santa(c, t):
    L = 6.0
    tt = t % L
    p = tt / L
    backdrop(c, p, (10, 18, 54), (6, 10, 34), "is")
    bob = int(round(sin(TAU * p * 2)))
    sw = sin(TAU * p * 2)
    lay = layer()  # beard
    ellipse(lay, 32, 42, 19, 14, WHT)
    for i, x in enumerate((17, 24, 32, 40, 47)):
        disc(lay, x, 51 + (3 if i in (1, 2, 3) else 0) + (1 if i == 2 else 0), 4, WHT)
    for x in (20, 28, 36, 44):
        lay.put(x, 52, WHTD)
        lay.put(x, 53, WHTD)
    stamp(c, lay, dy=bob)
    lay = layer()  # face
    ellipse(lay, 32, 31, 13, 9, SKIN)
    stamp(c, lay, dy=bob)
    eyes(c, 32, 30 + bob, 6, is_blink(tt))
    cheeks(c, 32, 33 + bob, 10)
    lay = layer()  # moustache and mouth
    ellipse(lay, 27, 39, 6, 3, WHT)
    ellipse(lay, 37, 39, 6, 3, WHT)
    stamp(c, lay, dy=bob)
    rect(c, 30, 42 + bob, 34, 43 + bob, (150, 30, 40))
    lay = layer()
    disc(lay, 32, 36, 2.6, (245, 130, 120))
    stamp(c, lay, dy=bob)
    c.put(31, 35 + bob, (255, 200, 190))
    lay = layer()  # hat
    for i in range(18):
        w = 3 + i * 0.85
        rect(lay, int(34 - w), 4 + i, int(34 + w * 0.9), 4 + i, RED)
        rect(lay, int(34 + w * 0.45), 4 + i, int(34 + w * 0.9), 4 + i, REDD)
    for i in range(10):
        rect(lay, 38 + i, 4 + i // 2 + i, 43 + i, 8 + i // 2 + i, RED)
    stamp(c, lay, dy=bob, shear=-sw * 0.08, pivot=22)
    lay = layer()
    disc(lay, 51 + int(round(sw * 2)), 21 + int(abs(sw) * 1), 4, WHT)
    stamp(c, lay, dy=bob)
    lay = layer()  # brim
    rect(lay, 15, 19, 49, 24, WHT)
    rect(lay, 14, 20, 50, 23, WHT)
    hline(lay, 16, 48, 24, WHTD)
    stamp(c, lay, dy=bob)


# ---------------------------------------------------------------- tree
def icon_tree(c, t):
    L = 6.0
    tt = t % L
    p = tt / L
    backdrop(c, p, (10, 14, 50), (6, 8, 30), "it")
    sh = sin(TAU * p * 2) * 0.04
    lay = layer()
    rect(lay, 28, 52, 35, 59, (150, 95, 50))
    rect(lay, 33, 52, 35, 59, (110, 68, 36))
    stamp(c, lay)
    for i, (top, h, hw) in enumerate(((36, 17, 23), (23, 17, 18), (11, 16, 13))):
        lay = layer()
        for k in range(h):
            w = int(hw * (0.25 + 0.75 * (k + 1) / h))
            rect(lay, 31 - w, top + k, 32 + w, top + k, GRN)
            rect(lay, 32 + w // 2, top + k, 32 + w, top + k, GRND)
        for d in (-1, 1):
            disc(lay, 31.5 + d * (hw - 1), top + h - 1, 1.5, GRN if d < 0 else GRND)
        stamp(c, lay, shear=sh, pivot=58)
    k2 = lambda y: int(round(sh * (y - 58)))  # noqa: E731
    for i, (x, y, ch) in enumerate(
        (
            (16, 49, "R"),
            (31, 38, "Y"),
            (46, 49, "U"),
            (23, 34, "P"),
            (40, 34, "R"),
            (31, 29, "C"),
            (36, 21, "O"),
            (27, 19, "Y"),
        )
    ):
        col = PAL[ch]
        on = (i + int(tt * 2)) % 3 != 0
        disc(c, x + k2(y), y, 2.2, OUT)
        disc(c, x + k2(y), y, 1.5, col if on else scale(col, 0.55))
        if on:
            c.put(x + k2(y) - 1, y - 1, (255, 255, 255))
    eyes(c, 31 + k2(45), 44, 5, is_blink(tt, 3.0, 2.0), OUT)
    smile(c, 31 + k2(46), 46, OUT)
    cheeks(c, 31 + k2(46), 45, 9, (130, 230, 140))
    lay = layer()
    sx = 32 + k2(8)
    disc(lay, sx, 8, 3, GOLD)
    for a in range(5):
        an = -math.pi / 2 + a * TAU / 5
        line(lay, sx, 8, sx + 5.6 * cos(an), 8 + 5.6 * sin(an), GOLD)
        line(lay, sx + cos(an + 0.5), 8 + sin(an + 0.5), sx + 4.5 * cos(an), 8 + 4.5 * sin(an), GOLD)
    stamp(c, lay)
    glow(c, sx, 8, 9, (255, 210, 80), 0.3 + 0.3 * sin(TAU * p * 3) ** 2)
    c.put(sx - 1, 7, (255, 255, 230))


# ---------------------------------------------------------------- snowman
def icon_snowman(c, t):
    L = 6.0
    tt = t % L
    p = tt / L
    backdrop(c, p, (8, 20, 56), (6, 12, 36), "im")
    sw = sin(TAU * p * 2)
    lay = layer()
    wave = int(round(sw * 3))
    line(lay, 14, 40, 4, 32 + wave, (130, 85, 45))
    line(lay, 14, 41, 4, 33 + wave, (130, 85, 45))
    line(lay, 7, 34 + wave, 5, 29 + wave, (130, 85, 45))
    line(lay, 50, 40, 60, 34, (130, 85, 45))
    line(lay, 50, 41, 60, 35, (130, 85, 45))
    line(lay, 57, 36, 60, 31, (130, 85, 45))
    stamp(c, lay)
    lay = layer()
    ellipse(lay, 32, 46, 17, 13, WHT)
    for dy in range(-12, 14):
        w = 17 * math.sqrt(max(0, 1 - (dy / 13.4) ** 2))
        rect(lay, int(32 + w * 0.6), 46 + dy, int(32 + w), 46 + dy, WHTD)
    stamp(c, lay)
    for y in (42, 48, 54):
        disc(c, 32, y, 1.6, OUT)
    lay = layer()
    ellipse(lay, 32, 24, 13, 11, WHT)
    for dy in range(-10, 12):
        w = 13 * math.sqrt(max(0, 1 - (dy / 11.4) ** 2))
        rect(lay, int(32 + w * 0.65), 24 + dy, int(32 + w), 24 + dy, WHTD)
    stamp(c, lay)
    eyes(c, 31, 23, 6, is_blink(tt, 3.0, 1.0))
    smile(c, 31, 27, OUT, 3)
    cheeks(c, 31, 25, 10)
    lay = layer()
    for k in range(8):
        rect(lay, 31 + k, 24 + k // 4, 31 + k, 26 - k // 3, (255, 140, 30))
    stamp(c, lay)
    lay = layer()  # scarf
    rect(lay, 19, 33, 45, 37, RED)
    fl = int(round(sw))
    for k in range(9):
        rect(lay, 39 + (fl if k > 4 else 0), 37 + k, 44 + (fl if k > 4 else 0), 37 + k, RED if k % 4 < 2 else GRN)
    for x in range(21, 45, 6):
        rect(lay, x, 33, x + 2, 37, GRN)
    stamp(c, lay)
    lay = layer()  # hat
    rect(lay, 22, 2, 42, 12, (44, 44, 62))
    rect(lay, 17, 12, 47, 14, (44, 44, 62))
    rect(lay, 22, 9, 42, 11, RED)
    rect(lay, 38, 2, 42, 8, (30, 30, 44))
    stamp(c, lay, shear=-sw * 0.06, pivot=14)


# ---------------------------------------------------------------- reindeer
def icon_reindeer(c, t):
    L = 6.0
    tt = t % L
    p = tt / L
    backdrop(c, p, (12, 30, 40), (6, 14, 26), "ir")
    br, brd, lt = (176, 112, 58), (130, 78, 40), (232, 196, 150)
    tilt = sin(TAU * p * 2) * 0.05
    wig = 1 if 3.0 < tt < 3.5 and int(tt * 10) % 2 else 0
    lay = layer()  # antlers
    for d in (-1, 1):
        for o in (0, 1, 2):
            line(lay, 32 + d * 9 + o * d, 20, 32 + d * 15 + o * d, 4, (222, 178, 110))
        for o in (0, 1):
            line(lay, 32 + d * 13, 12 + o, 32 + d * 21, 8 + o, (222, 178, 110))
            line(lay, 32 + d * 11, 16 + o, 32 + d * 6, 8 + o, (222, 178, 110))
            line(lay, 32 + d * 15, 7 + o, 32 + d * 19, 2 + o, (222, 178, 110))
    stamp(c, lay, shear=tilt, pivot=50)
    lay = layer()  # ears
    for d in (-1, 1):
        ellipse(lay, 32 + d * 19, 25 - wig * (d > 0), 6, 3.5, br)
        ellipse(lay, 32 + d * 19, 25 - wig * (d > 0), 3, 1.5, PINK)
    stamp(c, lay, shear=tilt, pivot=50)
    lay = layer()
    ellipse(lay, 32, 34, 16, 15, br)
    for dy in range(-14, 16):
        w = 16 * math.sqrt(max(0, 1 - (dy / 15.4) ** 2))
        rect(lay, int(32 + w * 0.7), 34 + dy, int(32 + w), 34 + dy, brd)
    ellipse(lay, 32, 47, 12, 9, br)
    stamp(c, lay, shear=tilt, pivot=50)
    lay = layer()
    ellipse(lay, 32, 47, 10, 7, lt)
    stamp(c, lay, shear=tilt, pivot=50, outline=None)
    k = int(round(tilt * (30 - 50)))
    eyes(c, 32 + k, 33, 7, is_blink(tt, 3.0, 0.5))
    cheeks(c, 32 + k, 37, 12)
    smile(c, 32, 50, (110, 60, 40), 3)
    pulse = 0.5 + 0.5 * sin(TAU * p * 3)
    glow(c, 32, 43, 11, (255, 40, 40), 0.25 + 0.3 * pulse)
    lay = layer()
    ellipse(lay, 32, 43, 5, 4, mix((225, 30, 40), (255, 90, 80), pulse))
    stamp(c, lay)
    rect(c, 30, 41, 31, 41, (255, 200, 200))


# ---------------------------------------------------------------- gingerbread man
def icon_gingerbread(c, t):
    L = 6.0
    tt = t % L
    p = tt / L
    backdrop(c, p, (40, 14, 30), (22, 8, 18), "ig", False)
    g = (200, 125, 55)
    hop = int(abs(sin(TAU * p * 3)) * 2)
    wave = sin(TAU * p * 6) if 1.0 < tt < 4.0 else 0
    lay = layer()
    for d in (-1, 1):  # legs
        for k in range(14):
            x = 32 + d * (5 + k * 0.35)
            rect(lay, int(x - 4), 43 + k, int(x + 4), 43 + k, g)
    # arms: the right one waves
    for k in range(13):
        rect(lay, 22 - k, 30 + k // 3, 22 - k, 37 + k // 3 - k // 6, g)
    ax, ay = 42, 33
    ang = -0.15 - 0.55 - 0.35 * wave if 1.0 < tt < 4.0 else 0.25
    for k in range(26):
        s = k / 2.0
        px, py = ax + s * cos(ang), ay + s * sin(ang)
        for u in range(-7, 8):
            lay.put(int(round(px - u / 2.0 * sin(ang))), int(round(py + u / 2.0 * cos(ang))), g)
    rect(lay, 22, 28, 42, 46, g)
    ellipse(lay, 32, 37, 11, 10, g)
    stamp(c, lay, dy=-hop)
    lay = layer()
    ellipse(lay, 32, 16, 12, 11, g)
    stamp(c, lay, dy=-hop)
    y0 = -hop
    eyes(c, 32, 15 + y0, 5, is_blink(tt, 3.0, 2.3), (90, 44, 20))
    smile(c, 32, 19 + y0, (90, 44, 20), 3)
    cheeks(c, 32, 17 + y0, 9, (245, 130, 120))
    for x in range(22, 43):  # icing squiggles
        if x % 4 < 2:
            c.put(x, 6 + y0 + (1 if x < 25 or x > 39 else 0) + (2 if x < 23 or x > 41 else 0), WHT)
    for d in (-1, 1):
        for k in range(8):
            c.put(32 + d * 5 + d * int(k * 0.35) - 3 + k, 54 + y0 + (k % 2), WHT)
    for k in range(5):
        c.put(11 + k, 31 + y0 + (k % 2), WHT)
    for y in (36, 41):
        disc(c, 32, y + y0, 1.6, (90, 44, 20))
        disc(c, 32, y + y0, 1.0, GRN if y == 36 else (80, 170, 255))
    lay = layer()  # bow tie
    for d in (-1, 1):
        for k in range(6):
            rect(lay, 32 + d * (1 + k), 28 - k // 2, 32 + d * (1 + k), 30 + k // 2, RED)
    rect(lay, 31, 28, 33, 30, REDD)
    stamp(c, lay, dy=-hop)
    ellipse(c, 32, 60, 14 - hop * 2, 1.5, (14, 5, 12))


# ---------------------------------------------------------------- bell
def icon_bell(c, t):
    L = 6.0
    tt = t % L
    p = tt / L
    backdrop(c, p, (14, 12, 50), (8, 6, 28), "ib", False)
    sw = sin(TAU * p * 3)
    sh = sw * 0.16
    cl = sin(TAU * p * 3 - 0.9) * 6
    lay = layer()
    disc(lay, 32 + cl, 55, 3.5, GOLDD)
    stamp(c, lay, shear=sh, pivot=12)
    lay = layer()
    for y in range(16, 50):
        u = (y - 16) / 33.0
        w = 6 + 12 * u**0.6 + (5 if y > 45 else 0) + (2 if y > 47 else 0)
        rect(lay, int(32 - w), y, int(32 + w), y, GOLD)
        rect(lay, int(32 + w * 0.5), y, int(32 + w), y, GOLDD)
        lay.put(int(32 - w * 0.6), y, (255, 240, 170))
    hline(lay, 12, 52, 46, GOLDD)
    stamp(c, lay, shear=sh, pivot=12)
    k1 = lambda y: int(round(sh * (y - 12)))  # noqa: E731
    eyes(c, 31 + k1(32), 32, 6, is_blink(tt, 3.0, 2.2), OUT)
    smile(c, 31 + k1(36), 36, OUT, 3)
    cheeks(c, 31 + k1(35), 35, 10, (255, 150, 110))
    lay = layer()  # bow
    for d in (-1, 1):
        for k in range(10):
            rect(lay, 32 + d * (2 + k), 12 - k // 2, 32 + d * (2 + k), 14 + k // 2, RED)
        for k in range(7):
            rect(lay, 32 + d * (2 + k) - 1, 16 + k, 32 + d * (2 + k) + 1, 16 + k, REDD)
    stamp(c, lay)
    lay = layer()
    rect(lay, 30, 10, 34, 15, RED)
    stamp(c, lay)
    for d in (-1, 1):  # ringing
        if sw * d > 0.3:
            for k in range(3):
                for i in range(-3, 4):
                    a = i * 0.16
                    add(
                        c,
                        int(32 + d * (26 + k * 3) * cos(a)),
                        int(40 + (26 + k * 3) * sin(a)),
                        (255, 230, 140),
                        0.8 - k * 0.22,
                    )


SCENES = {  # name -> (seconds per loop, render(canvas, t))
    "icon_tree": (6, icon_tree),
    "icon_snowman": (6, icon_snowman),
    "icon_bell": (6, icon_bell),
    "icon_santa": (6, icon_santa),
    "icon_gingerbread": (6, icon_gingerbread),
    "icon_reindeer": (6, icon_reindeer),
}
