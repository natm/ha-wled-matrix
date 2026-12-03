"""Christmas palette, scenery and people (64x64, pure functions of time). Shapes: utils/draw.py."""

import math

from ...utils import draw
from ...utils.canvas import scale
from ...utils.draw import TAU, ellipse, fade, line, mix, rect, vgradient
from ...utils.noise import rand
from ...utils.text import TINY, draw_text

sin, cos = math.sin, math.cos


SKIN = (240, 180, 140)


SNOW = (150, 165, 200)


SNOW_D = (80, 95, 150)


PAL = {
    "R": (220, 30, 30), "r": (140, 15, 20), "W": (235, 235, 235), "w": (150, 160, 180), "S": SKIN,
    "K": (15, 15, 22), "k": (60, 60, 70), "G": (20, 160, 60), "g": (10, 95, 40), "Y": (255, 200, 40),
    "y": (190, 130, 20), "B": (140, 85, 40), "b": (90, 55, 25), "U": (40, 100, 230), "u": (20, 50, 140),
    "O": (255, 130, 20), "P": (255, 120, 160), "C": (80, 210, 240), "V": (160, 70, 220), "T": (200, 150, 90),
    "M": (120, 120, 135), "L": (200, 230, 255), "E": (250, 235, 200),
}  # fmt: skip


def edge_fade(c, tt, loop, d=0.5):
    """Fade to black around the loop point, for stories that end somewhere other than where they began."""
    fade(c, min(1.0, tt / d, (loop - tt) / d))


def sprite(c, rows, x, y, pal=PAL, flip=False):
    """`draw.sprite` in the Christmas palette."""
    draw.sprite(c, rows, x, y, pal, flip)


def tiny(c, s, x, y, col, align="left"):
    w = len(s) * 4 - 1
    if align == "center":
        x -= w // 2
    draw_text(c, s, x, y, col, TINY)


_memo = {}


def _table(seed, n, cols):
    key = (seed, n, cols)
    if key not in _memo:
        _memo[key] = [[rand(seed, i, j) for j in range(cols)] for i in range(n)]
    return _memo[key]


def stars(c, p, n, seed="s", ymax=40, col=(220, 220, 255)):
    for a, b, d, e in _table(seed, n, 4):
        tw = 0.5 + 0.5 * sin(TAU * (p * (1 + int(d * 3)) + e))
        c.put(int(a * 64), int(b * ymax), scale(col, 0.25 + 0.75 * tw))


def snow(c, p, n=40, seed="f", col=(210, 220, 240), falls=1, ymax=64, wind=0):
    """Falling flakes; each falls a whole number of times per loop so the loop is seamless."""
    for i, (a, b, d, e) in enumerate(_table(seed, n, 4)):
        k = falls + i % 2
        f = (p * k + b) % 1
        y = int(f * (ymax + 4)) - 2
        x = int(a * 64 + sin(TAU * (p * (1 + i % 3) + d)) * 2 + wind * f * 64) % 64
        if y < ymax:
            c.put(x, y, scale(col, 0.45 + 0.55 * e))


def sky(c, top=(2, 3, 16), bot=(10, 18, 48), y1=63):
    vgradient(c, top, bot, 0, y1)


def snowground(c, y0, amp=2.0, freq=0.1, ph=0.0, col=SNOW, dark=SNOW_D, deep=(35, 45, 95)):
    for x in range(64):
        top = y0 + int(round(amp * sin(x * freq + ph)))
        for y in range(max(0, top), 64):
            c.px[y * 64 + x] = col if y == top else mix(dark, deep, (y - top) / 14.0)


def pine(c, cx, base, h, col=(16, 120, 55), dark=(8, 75, 38), snowc=None, tiers=3, hw=None, trunk=(95, 60, 30)):
    """An upright fir: trunk at the bottom, `tiers` flared layers, lit from the left."""
    hw = hw or h * 0.3
    rect(c, cx - 1, base - 2, cx + (1 if h > 14 else 0), base, trunk)
    th = h - 3
    for i in range(th):
        u = (i + 1) / th
        tier = (u * tiers) % 1 or 1
        w = int(round(hw * (0.2 + 0.8 * u) * (0.5 + 0.5 * tier)))
        y = base - 3 - (th - 1 - i)
        rect(c, cx - w, y, cx + w, y, col)
        if w > 1:
            rect(c, cx + (w + 1) // 2, y, cx + w, y, dark)
        if snowc and tier > 0.86 and w > 1:
            rect(c, cx - w, y, cx - w + 1, y, snowc)
            c.put(cx + w, y, snowc)
    if snowc:
        c.put(cx, base - h, snowc)


def pine_rot(c, bx, by, h, ang, col=(16, 120, 55), dark=(8, 75, 38), snowc=None, tiers=3, hw=None):
    """A fir leaning `ang` radians clockwise about its base (bx, by)."""
    hw = hw or h * 0.3
    sa, ca = sin(ang), cos(ang)
    th = h - 3
    for i in range(h * 2):
        d = i / 2.0
        if d < 3:
            w, tier, u = 1.0, 0, 0
        else:
            u = (th - (d - 3)) / th
            tier = (u * tiers) % 1 or 1
            w = hw * (0.2 + 0.8 * u) * (0.5 + 0.5 * tier)
        for j in range(int(-w * 2), int(w * 2) + 1):
            s = j / 2.0
            if d < 3:
                colr = (95, 60, 30)
            elif snowc and tier > 0.86 and abs(s) > w - 1.5:
                colr = snowc
            else:
                colr = dark if s > w * 0.4 else col
            c.put(int(round(bx + d * sa + s * ca)), int(round(by - d * ca + s * sa)), colr)


def person(c, x, y, coat, hat=None, skin=SKIN, legs=(45, 45, 70), step=None, arms=0, face=1, scarf=None,
           mouth=False, small=False, bobble=None):  # fmt: skip
    """A little person about 12 px tall (9 if `small`), feet on row y, centred on x.
    step: None standing, else a walk phase (any float). arms: 0 down, 1 both up, 2 forward, 3 one up (waving)."""
    x, y = int(round(x)), int(round(y))
    ll = 2 if small else 3
    bl = 3 if small else 4
    f = int(step * 2) % 2 if step is not None else -1
    for side, lx in ((0, x - 1), (1, x + 1)):
        lift = 1 if f == side else 0
        dx = face if f == side else 0
        for k in range(ll - lift):
            c.put(
                lx + (dx if k == ll - lift - 1 else 0), y - ll + 1 + k + 0, legs if k < ll - lift - 1 else (20, 20, 28)
            )
    by = y - ll
    rect(c, x - 1, by - bl + 1, x + 1, by, coat)
    top = by - bl + 1
    arm = scale(coat, 0.75)
    if arms == 0:
        for k in range(bl - 1):
            c.put(x - 2, top + k, arm)
            c.put(x + 2, top + k, arm)
    elif arms == 1:
        for dx in (-1, 1):
            c.put(x + 2 * dx, top, arm)
            c.put(x + 3 * dx, top - 1, arm)
            c.put(x + 3 * dx, top - 2, skin)
    elif arms == 2:
        c.put(x - 2 * face, top, arm)
        c.put(x - 2 * face, top + 1, arm)
        c.put(x + 2 * face, top + 1, arm)
        c.put(x + 3 * face, top + 1, skin)
    elif arms == 3:
        c.put(x - 2 * face, top, arm)
        c.put(x - 2 * face, top + 1, arm)
        c.put(x + 2 * face, top, arm)
        c.put(x + 3 * face, top - 1, arm)
        c.put(x + 3 * face, top - 2, skin)
    if scarf:
        rect(c, x - 1, top, x + 1, top, scarf)
        c.put(x - face, top + 1, scarf)
    rect(c, x - 1, top - 3, x + 1, top - 1, skin)
    c.put(x + face, top - 2, (30, 20, 20))
    if mouth:
        c.put(x + face, top - 1, (120, 20, 20))
    if hat:
        rect(c, x - 1, top - 4, x + 1, top - 4, hat)
        c.put(x, top - 5, hat)
        c.put(x - face, top - 5, hat)
        if bobble:
            c.put(x - face, top - 6, bobble)
    return top


def bigperson(c, x, y, coat, hat=None, hatstyle="beanie", scarf=None, mouth=False, book=False, skin=SKIN,
              legs=(40, 40, 70), tall=10, arms=0):  # fmt: skip
    """A character about 24 px tall, facing the viewer, feet on row y."""
    x, y = int(round(x)), int(round(y))
    rect(c, x - 3, y - 1, x - 1, y, (25, 20, 25))
    rect(c, x + 1, y - 1, x + 3, y, (25, 20, 25))
    rect(c, x - 3, y - 4, x - 1, y - 2, legs)
    rect(c, x + 1, y - 4, x + 3, y - 2, legs)
    top = y - 4 - tall
    dark = scale(coat, 0.7)
    for i in range(tall):
        w = 3 + (1 if i > 1 else 0) + (1 if i > tall - 3 else 0)
        rect(c, x - w, top + i, x + w, top + i, coat)
        if i % 3 == 2 and i < tall - 1:
            c.put(x, top + i, dark)
    hy = top + 5
    if arms == 2:
        pass
    elif arms == 1:
        for dx in (-1, 1):
            line(c, x + 4 * dx, top + 1, x + 7 * dx, top - 3, dark)
            c.put(x + 7 * dx, top - 4, skin)
    elif book:
        for dx in (-1, 1):
            line(c, x + 5 * dx, top + 1, x + 4 * dx, hy, dark)
        rect(c, x - 3, hy - 1, x + 3, hy + 1, (230, 225, 200))
        rect(c, x, hy - 1, x, hy + 1, (150, 40, 40))
        c.put(x - 4, hy, skin)
        c.put(x + 4, hy, skin)
    else:
        for dx in (-1, 1):
            rect(c, x + 5 * dx, top + 1, x + 5 * dx, top + 6, dark)
            c.put(x + 5 * dx, top + 7, skin)
    if scarf:
        rect(c, x - 3, top - 1, x + 3, top, scarf)
        rect(c, x + 2, top + 1, x + 3, top + 4, scarf)
    cy = top - 4
    ellipse(c, x, cy, 3, 3, skin)
    c.put(x - 1, cy - 1, (30, 20, 20))
    c.put(x + 1, cy - 1, (30, 20, 20))
    c.put(x - 3, cy + 1, (250, 140, 130))
    c.put(x + 3, cy + 1, (250, 140, 130))
    if mouth:
        rect(c, x - 1, cy + 1, x + 1, cy + 2, (110, 15, 25))
    else:
        rect(c, x - 1, cy + 2, x + 1, cy + 2, (150, 60, 60))
    if hat:
        if hatstyle == "top":
            rect(c, x - 3, cy - 8, x + 3, cy - 3, hat)
            rect(c, x - 5, cy - 3, x + 5, cy - 3, hat)
            rect(c, x - 3, cy - 4, x + 3, cy - 4, (200, 40, 40))
        elif hatstyle == "santa":
            rect(c, x - 4, cy - 3, x + 4, cy - 2, (235, 235, 235))
            rect(c, x - 3, cy - 5, x + 3, cy - 4, hat)
            rect(c, x - 1, cy - 7, x + 3, cy - 6, hat)
            rect(c, x + 3, cy - 6, x + 5, cy - 5, hat)
            rect(c, x + 5, cy - 5, x + 6, cy - 4, (235, 235, 235))
        else:
            rect(c, x - 4, cy - 3, x + 4, cy - 2, scale(hat, 0.7))
            rect(c, x - 3, cy - 5, x + 3, cy - 4, hat)
            rect(c, x - 2, cy - 6, x + 2, cy - 6, hat)
            rect(c, x - 1, cy - 8, x + 1, cy - 7, (235, 235, 235))
    return cy
