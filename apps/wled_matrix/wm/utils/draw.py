"""Drawing helpers shared between screens: easing and colour maths, shapes, light and bitmap sprites.

Everything draws on a `Canvas` of any size and clips to it. Colours are (r, g, b) tuples; for dimming one use
`canvas.scale`.
"""

import math

TAU = math.tau


def clamp(v, lo=0.0, hi=1.0):
    return lo if v < lo else hi if v > hi else v


def seg(x, a, b):
    """0 before a, 1 after b, linear between."""
    return clamp((x - a) / (b - a))


def ease(x):
    """Smoothstep: 0..1 with a gentle start and stop."""
    x = clamp(x)
    return x * x * (3 - 2 * x)


def mix(a, b, k):
    """The colour `k` (0..1) of the way from a to b."""
    k = clamp(k)
    return (int(a[0] + (b[0] - a[0]) * k), int(a[1] + (b[1] - a[1]) * k), int(a[2] + (b[2] - a[2]) * k))


def vgradient(c, top, bot, y0=0, y1=None):
    """Vertical gradient over full rows y0..y1 (default: to the bottom)."""
    y1 = c.h - 1 if y1 is None else y1
    n = max(1, y1 - y0)
    for y in range(max(0, y0), min(c.h - 1, y1) + 1):
        c.px[y * c.w : (y + 1) * c.w] = [mix(top, bot, (y - y0) / n)] * c.w


def rect(c, x0, y0, x1, y1, col):
    x0, x1 = max(0, int(x0)), min(c.w - 1, int(x1))
    if x1 < x0:
        return
    n = x1 - x0 + 1
    for y in range(max(0, int(y0)), min(c.h - 1, int(y1)) + 1):
        c.px[y * c.w + x0 : y * c.w + x0 + n] = [col] * n


def hline(c, x0, x1, y, col):
    rect(c, x0, y, x1, y, col)


def line_points(x0, y0, x1, y1):
    """The pixels of a line between two whole-number points, in order (Bresenham)."""
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    points = [(x0, y0)]
    while x0 != x1 or y0 != y1:
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy
        points.append((x0, y0))
    return points


def line(c, x0, y0, x1, y1, col):
    for x, y in line_points(int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))):
        c.put(x, y, col)


def ellipse(c, cx, cy, rx, ry, col):
    cy = int(round(cy))
    ry = max(0.5, ry)
    for dy in range(-int(ry), int(ry) + 1):
        w = rx * math.sqrt(max(0.0, 1 - (dy / (ry + 0.4)) ** 2))
        rect(c, int(round(cx - w)), cy + dy, int(round(cx + w)), cy + dy, col)


def disc(c, cx, cy, r, col):
    ellipse(c, cx, cy, r, r, col)


def ring(c, cx, cy, r, col, n=0):
    n = n or int(r * 7) + 6
    for i in range(n):
        a = TAU * i / n
        c.put(int(round(cx + r * math.cos(a))), int(round(cy + r * math.sin(a))), col)


def tri(c, cx, top, h, hw, col):
    """Filled triangle, apex at (cx, top), `h` rows tall, half-width `hw` at the base."""
    for i in range(int(h)):
        w = int(hw * (i + 1) / h)
        rect(c, cx - w, top + i, cx + w, top + i, col)


def add(c, x, y, col, k=1.0):
    """Add `k` times `col` to the pixel at (x, y)."""
    if 0 <= x < c.w and 0 <= y < c.h and k > 0:
        o = c.px[y * c.w + x]
        c.px[y * c.w + x] = (
            min(255, o[0] + int(col[0] * k)),
            min(255, o[1] + int(col[1] * k)),
            min(255, o[2] + int(col[2] * k)),
        )


def glow(c, cx, cy, r, col, k=1.0):
    """Soft additive light."""
    cx, cy = int(round(cx)), int(round(cy))
    ri = int(r)
    for dy in range(-ri, ri + 1):
        for dx in range(-ri, ri + 1):
            d = math.hypot(dx, dy) / r
            if d < 1:
                add(c, cx + dx, cy + dy, col, k * (1 - d) ** 2)


def fade(c, k):
    """Dim the whole canvas to `k` (0..1)."""
    if k >= 1:
        return
    k = max(0.0, k)
    c.px[:] = [(int(p[0] * k), int(p[1] * k), int(p[2] * k)) for p in c.px]


def sprite(c, rows, x, y, pal, flip=False):
    """A bitmap given as rows of characters, top left at (x, y); characters not in `pal` are see-through."""
    put = c.put
    x, y = int(round(x)), int(round(y))
    for gy, row in enumerate(rows):
        n = len(row) - 1
        for gx, ch in enumerate(row):
            col = pal.get(ch)
            if col is not None:
                put(x + (n - gx if flip else gx), y + gy, col)
