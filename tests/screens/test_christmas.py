"""The Christmas screen. Run from the repo root: python3 -m unittest discover tests"""

import datetime
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "apps", "wled_matrix"))

from wm.screens import build  # noqa: E402
from wm.screens.christmas import DAILY, SCENES, render_christmas, scene_for  # noqa: E402

DEC = datetime.datetime(2026, 12, 3, 18, 0, tzinfo=datetime.timezone.utc)
NOV = DEC.replace(month=11)


class FakeHost:
    def __init__(self, now=DEC, states=None):
        self.args, self.rng, self.mdi, self.states = {}, random.Random(0), None, states or {}
        self.when = now

    def get_state(self, entity, attribute=None):
        return self.states.get(entity)

    def now(self):
        return self.when


def frame(name, t, **kw):
    return render_christmas({"style": name}, now=DEC, t=t, **kw)


class Scenes(unittest.TestCase):
    def test_every_scene_draws_moves_and_loops(self):
        for name, (loop, _) in SCENES.items():
            with self.subTest(scene=name):
                frames = [frame(name, loop * i / 8 + 0.25) for i in range(8)]
                for px in frames:
                    self.assertEqual(len(px), 64 * 64)
                    self.assertTrue(all(len(p) == 3 and all(0 <= v <= 255 for v in p) for p in px))
                self.assertGreater(len({tuple(px) for px in frames}), 3)
                self.assertEqual(frame(name, 0.25), frame(name, 0.25 + loop))

    def test_night_holds_still(self):
        self.assertEqual(frame("robin", 1.0, night=True), frame("robin", 5.0, night=True))

    def test_the_night_still_has_santa_in_it(self):
        for name in ("sleigh_moon", "chimney"):
            self.assertNotEqual(frame(name, 0.0, night=True), frame(name, 0.0), name)

    def test_other_sizes_are_centred(self):
        wide = frame("robin", 1.0, width=80, height=64)
        self.assertEqual(len(wide), 80 * 64)
        self.assertEqual(wide[8:72], frame("robin", 1.0)[:64])


class Days(unittest.TestCase):
    def test_each_day_of_december_has_its_own_scene(self):
        self.assertEqual(sorted(scene_for({}, day) for day in range(1, 32)), sorted(SCENES))
        self.assertEqual(len(SCENES), 31)

    def test_the_order_is_stable(self):
        # Hashes of the names, not Python's hash(), so a restart doesn't reshuffle the calendar
        self.assertEqual(DAILY[:3], ["crackers", "train", "stockings"])

    def test_the_day_picks_the_scene(self):
        screen = build(FakeHost(), "x", {"christmas": None})
        expected = render_christmas({"style": DAILY[2]}, now=DEC, t=1.0)
        self.assertEqual(screen.render(64, 64, night=False, t=1.0, now=DEC), expected)

    def test_a_style_is_fixed(self):
        self.assertEqual(scene_for({"style": "robin"}, 1), "robin")
        self.assertEqual(scene_for({"style": "robin"}, 25), "robin")


class Visibility(unittest.TestCase):
    def test_daily_is_a_december_screen_and_a_style_is_not(self):
        self.assertTrue(build(FakeHost(DEC), "x", {"christmas": {}}).visible())
        self.assertFalse(build(FakeHost(NOV), "x", {"christmas": {}}).visible())
        self.assertTrue(build(FakeHost(NOV), "x", {"christmas": {"style": "robin"}}).visible())

    def test_show_if_still_applies(self):
        screen = {"christmas": {}, "show_if": "input_boolean.xmas"}
        self.assertFalse(build(FakeHost(), "x", screen).visible())
        self.assertTrue(build(FakeHost(states={"input_boolean.xmas": "on"}), "x", screen).visible())

    def test_an_unknown_style_is_named(self):
        with self.assertRaisesRegex(ValueError, "nope"):
            build(FakeHost(), "x", {"christmas": {"style": "nope"}})

    def test_ten_frames_a_second_unless_set(self):
        self.assertEqual(build(FakeHost(), "x", {"christmas": {}}).frame_rate, 10)
        self.assertEqual(build(FakeHost(), "x", {"christmas": {}, "frame_rate": 5}).frame_rate, 5)


if __name__ == "__main__":
    unittest.main()
