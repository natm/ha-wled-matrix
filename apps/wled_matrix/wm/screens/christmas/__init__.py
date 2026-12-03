"""Christmas screen: animated festive scenes, a different one each day of December or one you choose. No entities.

    christmas:
      christmas:
        style: skating   # optional: always this scene; leave it out for one a day in December

Each scene is a `render(canvas, t)` drawing one 64x64 frame as a pure function of `t`, repeating every few seconds.
Without `style` the screen is in the rotation in December only, and the day of the month picks the scene: the names
are put in the order of their hashes, so the 31 days get 31 different scenes in an order that stays the same across
restarts. The frame rate defaults to 10.
"""

import hashlib

from ...utils.canvas import TextCanvas
from ..base import Screen
from . import icons, indoors, outdoors

SCENES = {**outdoors.SCENES, **indoors.SCENES, **icons.SCENES}  # name -> (seconds per loop, render)
DAILY = sorted(SCENES, key=lambda name: hashlib.sha256(name.encode()).digest())  # DAILY[0] is the 1st
STILL = {"sleigh_moon": 4.0, "chimney": 3.75}  # night's still, where halfway through has nobody in it
SIZE = 64  # the scenes are drawn for a 64x64 matrix; other sizes get the picture centred


def scene_for(cfg, day):
    """The scene's name: `style` if the config has one, else the one for this day of the month."""
    return (cfg or {}).get("style") or DAILY[(day - 1) % len(DAILY)]


def render_christmas(cfg, width=SIZE, height=SIZE, *, now, t=0.0, night=False):
    """Pixels for a christmas frame. At night the scene holds one still frame."""
    name = scene_for(cfg, now.day)
    loop, draw = SCENES[name]
    c = TextCanvas(SIZE, SIZE)
    draw(c, STILL.get(name, loop / 2) if night else t)
    if (width, height) == (SIZE, SIZE):
        return c.px
    out = TextCanvas(width, height)
    ox, oy = (width - SIZE) // 2, (height - SIZE) // 2
    for y in range(SIZE):
        for x in range(SIZE):
            out.put(ox + x, oy + y, c.px[y * SIZE + x])
    return out.px


class ChristmasScreen(Screen):
    key = "christmas"

    def on_show(self):
        super().on_show()
        style = self.cfg.get("style")
        if style and style not in SCENES:
            raise ValueError(f"{self.name}: unknown christmas style {style!r}; one of {', '.join(SCENES)}")

    @property
    def frame_rate(self):
        return float(self.screen.get("frame_rate", 10))

    def visible(self):
        """With no `style` the screen is a December one; a chosen style shows all year."""
        return super().visible() and (bool(self.cfg.get("style")) or self.host.now().month == 12)

    def render(self, width, height, *, night, t, now):
        return render_christmas(self.cfg, width, height, now=now or self.host.now(), t=t, night=night)
