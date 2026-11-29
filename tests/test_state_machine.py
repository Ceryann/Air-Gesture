import unittest

from gesture_core.config import Config
from gesture_core.cursor_mapper import CursorMapper
from gesture_core.state_machine import GestureStateMachine, State
from gesture_core.types import FIST, NONE, OPEN_PALM, PINCH, PINCH_MIDDLE, SHAKA, TWO_FINGER
from tests.synth import ev

FPS = 30


class Driver:
    """Menyuapi state machine pada 30 fps dan mengumpulkan perintah."""
    def __init__(self, cfg=None):
        self.sm = GestureStateMachine(cfg or Config())
        self.i = 0
        self.cmds = []

    def feed(self, label, n=1, **kw):
        out = []
        for _ in range(n):
            t = self.i / FPS
            e = None if label is None else ev(label, t=t, **kw)
            out += self.sm.update(e, t)
            self.i += 1
        self.cmds += out
        return out

    def engage(self):
        """Masuk mode kursor: telapak terbuka ditahan > engage_hold_s."""
        self.feed(OPEN_PALM, 20)
        assert self.sm.state == State.CURSOR_ACTIVE, self.sm.state
        return self

    def count(self, action, cmds=None):
        return sum(1 for c in (self.cmds if cmds is None else cmds) if c.action == action)


class ModeTests(unittest.TestCase):
    def test_open_palm_must_be_held_to_engage(self):
        d = Driver()
        d.feed(OPEN_PALM, 8)                     # 0.27 s < engage_hold_s
        self.assertEqual(d.sm.state, State.IDLE)
        self.assertEqual(d.count("cursor_target"), 0)
        d.feed(OPEN_PALM, 12)
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)

    def test_engage_emits_mode_and_cursor_targets(self):
        d = Driver().engage()
        modes = [c.params["on"] for c in d.cmds if c.action == "mode"]
        self.assertEqual(modes, [True])
        self.assertEqual(d.count("reset_smoothing"), 1)
        out = d.feed(OPEN_PALM, 10)
        self.assertGreater(d.count("cursor_target", out), 5)

    def test_gestures_ignored_outside_mode(self):
        d = Driver()
        d.feed(PINCH, 20)
        d.feed(PINCH_MIDDLE, 20)
        d.feed(TWO_FINGER, 20, scroll_y=0.2)
        self.assertEqual(d.sm.state, State.IDLE)
        self.assertEqual(len(d.cmds), 0)

    def test_fist_exits_mode_then_gestures_ignored_until_reengage(self):
        d = Driver().engage()
        d.feed(FIST, 20)                         # > exit_hold_s
        self.assertEqual(d.sm.state, State.IDLE)
        self.assertEqual([c.params["on"] for c in d.cmds if c.action == "mode"], [True, False])
        out = d.feed(TWO_FINGER, 20, scroll_y=0.2)
        self.assertEqual(len(out), 0)
        d.feed(OPEN_PALM, 20)
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)

    def test_short_fist_does_not_exit(self):
        d = Driver().engage()
        d.feed(FIST, 6)                          # 0.2 s
        d.feed(OPEN_PALM, 4)
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)

    def test_transient_label_flicker_is_ignored(self):
        d = Driver().engage()
        d.feed(FIST, 1)                          # < confirm_frames
        d.feed(OPEN_PALM, 3)
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)

    def test_unknown_pose_keeps_mode_without_output(self):
        d = Driver().engage()
        d.feed(NONE, 5)
        out = d.feed(NONE, 20)
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)
        self.assertEqual(d.count("cursor_target", out[2:]), 0)

    def test_hand_lost_keeps_mode_then_exits(self):
        d = Driver().engage()
        d.feed(None, 3)                          # 0.1 s < grace
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)
        d.feed(None, 15)                         # 0.6 s total: > grace, < mode_lost_s
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)
        d.feed(None, 30)                         # > mode_lost_s
        self.assertEqual(d.sm.state, State.IDLE)


class LeftButtonTests(unittest.TestCase):
    def test_pinch_presses_and_release_lifts(self):
        d = Driver().engage()
        d.feed(PINCH, 3)
        self.assertEqual((d.count("mouse_down"), d.count("mouse_up")), (1, 0))
        self.assertEqual(d.sm.state, State.CLICK_PENDING)
        d.feed(OPEN_PALM, 6)
        self.assertEqual((d.count("mouse_down"), d.count("mouse_up")), (1, 1))
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)

    def test_long_pinch_becomes_drag_and_cursor_follows(self):
        d = Driver().engage()
        d.feed(PINCH, 8)
        self.assertEqual(d.sm.state, State.CLICK_PENDING)   # < drag_hold_s
        out = d.feed(PINCH, 20, palm=(0.7, 0.6))
        self.assertEqual(d.sm.state, State.DRAG_ACTIVE)
        self.assertGreater(d.count("cursor_target", out), 5)
        self.assertEqual(d.count("mouse_down"), 1)           # tidak ada klik berulang
        self.assertEqual(d.count("mouse_up"), 0)

    def test_drag_release_lifts_button_and_cursor_resumes_without_lock(self):
        d = Driver().engage()
        d.feed(PINCH, 25)
        out = d.feed(OPEN_PALM, 8)
        self.assertEqual(d.count("mouse_up"), 1)
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)
        self.assertGreater(d.count("cursor_target", out), 0)

    def test_cursor_frozen_while_pinching(self):
        d = Driver().engage()
        n = d.count("cursor_target")
        d.feed(PINCH, 10, palm=(0.9, 0.9))                   # < drag_hold_s
        self.assertEqual(d.count("cursor_target"), n)

    def test_second_pinch_after_release_presses_again(self):
        d = Driver().engage()
        d.feed(PINCH, 6)
        d.feed(OPEN_PALM, 6)
        d.feed(PINCH, 6)
        d.feed(OPEN_PALM, 6)
        self.assertEqual((d.count("mouse_down"), d.count("mouse_up")), (2, 2))

    def test_double_pinch_interval_within_400ms(self):
        d = Driver().engage()
        first = d.feed(PINCH, 3)
        d.feed(OPEN_PALM, 3)
        second = d.feed(PINCH, 3)
        t1 = [c.timestamp_ms for c in first if c.action == "mouse_down"][0]
        t2 = [c.timestamp_ms for c in second if c.action == "mouse_down"][0]
        self.assertLessEqual(t2 - t1, 400)

    def test_post_click_cursor_lock(self):
        d = Driver().engage()
        d.feed(PINCH, 3)
        out = d.feed(OPEN_PALM, 6)               # lepas di frame ke-3; sisa 0.1 s < lock 0.4 s
        self.assertEqual(d.count("mouse_up", out), 1)
        self.assertEqual(d.count("cursor_target", out), 0)
        out = d.feed(OPEN_PALM, 15)
        self.assertGreater(d.count("cursor_target", out), 0)

    def test_hand_lost_during_drag_releases_button(self):
        d = Driver().engage()
        d.feed(PINCH, 20)
        self.assertEqual(d.sm.state, State.DRAG_ACTIVE)
        d.feed(None, 10)                         # > lost_grace_s
        self.assertEqual(d.count("mouse_up"), 1)
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)

    def test_freeze_hotkey_releases_pressed_button(self):
        d = Driver().engage()
        d.feed(PINCH, 20)
        d.sm.request_freeze_toggle()
        d.feed(PINCH, 1)
        self.assertEqual(d.count("mouse_up"), 1)
        self.assertEqual(d.sm.state, State.FROZEN)

    def test_exit_never_leaves_button_down(self):
        d = Driver().engage()
        d.feed(PINCH, 20)
        d.feed(FIST, 40)
        self.assertEqual(d.count("mouse_down"), d.count("mouse_up"))

    def test_pinch_from_scroll_is_ignored(self):
        d = Driver().engage()
        d.feed(TWO_FINGER, 6, scroll_y=0.5)
        d.feed(PINCH, 6)
        self.assertEqual(d.count("mouse_down"), 0)


class RightClickTests(unittest.TestCase):
    def test_right_click_once_per_hold(self):
        d = Driver().engage()
        d.feed(PINCH_MIDDLE, 40)
        rc = [c for c in d.cmds if c.action == "click"]
        self.assertEqual(len(rc), 1)
        self.assertEqual(rc[0].params["button"], "right")
        self.assertEqual(d.sm.state, State.RIGHT_WAIT)

    def test_right_click_again_after_release(self):
        d = Driver().engage()
        d.feed(PINCH_MIDDLE, 6)
        d.feed(OPEN_PALM, 10)
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)
        d.feed(PINCH_MIDDLE, 6)
        self.assertEqual(d.count("click"), 2)

    def test_cursor_frozen_while_right_pinching(self):
        d = Driver().engage()
        n = d.count("cursor_target")
        d.feed(PINCH_MIDDLE, 10, palm=(0.9, 0.9))
        self.assertEqual(d.count("cursor_target"), n)


class ScrollTests(unittest.TestCase):
    def test_scroll_rate_control(self):
        d = Driver().engage()
        d.feed(TWO_FINGER, 6, scroll_y=0.50)     # anchor
        self.assertEqual(d.sm.state, State.SCROLL_ACTIVE)
        out = d.feed(TWO_FINGER, 10, scroll_y=0.49)    # di dalam deadzone
        self.assertEqual(d.count("scroll", out), 0)
        out = d.feed(TWO_FINGER, 10, scroll_y=0.40)    # naik 0.10 -> scroll naik
        notches = [c.params["notches"] for c in out if c.action == "scroll"]
        self.assertTrue(notches and all(n > 0 for n in notches))
        out = d.feed(TWO_FINGER, 10, scroll_y=0.60)    # turun -> negatif
        notches = [c.params["notches"] for c in out if c.action == "scroll"]
        self.assertTrue(notches and all(n < 0 for n in notches))

    def test_scroll_and_cursor_mutually_exclusive(self):
        d = Driver().engage()
        out = d.feed(TWO_FINGER, 10, scroll_y=0.3)
        self.assertEqual(d.count("cursor_target", out[2:]), 0)
        self.assertEqual(d.sm.state, State.SCROLL_ACTIVE)

    def test_scroll_back_to_cursor(self):
        d = Driver().engage()
        d.feed(TWO_FINGER, 8, scroll_y=0.5)
        out = d.feed(OPEN_PALM, 10)
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)
        self.assertGreater(d.count("cursor_target", out), 0)

    def test_scroll_max_rate_capped(self):
        cfg = Config()
        d = Driver(cfg).engage()
        d.feed(TWO_FINGER, 6, scroll_y=0.9)
        out = d.feed(TWO_FINGER, 10, scroll_y=0.0)
        per_frame = max(c.params["notches"] for c in out if c.action == "scroll")
        self.assertLessEqual(per_frame, cfg.scroll_max_rate / FPS + 1e-6)


class FreezeTests(unittest.TestCase):
    def test_freeze_by_shaka_hold_and_unfreeze(self):
        d = Driver().engage()
        d.feed(SHAKA, int(1.5 * FPS))
        self.assertNotEqual(d.sm.state, State.FROZEN)      # belum 2 detik
        d.feed(SHAKA, int(0.8 * FPS))
        self.assertEqual(d.sm.state, State.FROZEN)
        out = d.feed(OPEN_PALM, 30)                        # frozen: semua input dibuang
        self.assertEqual(len(out), 0)
        d.feed(SHAKA, int(2.3 * FPS))
        self.assertEqual(d.sm.state, State.IDLE)

    def test_freeze_works_from_idle_too(self):
        d = Driver()
        d.feed(SHAKA, int(2.5 * FPS))
        self.assertEqual(d.sm.state, State.FROZEN)

    def test_freeze_toggles_once_per_hold(self):
        d = Driver()
        d.feed(SHAKA, int(5 * FPS))
        self.assertEqual(d.count("freeze"), 1)

    def test_freeze_hotkey_toggle(self):
        d = Driver().engage()
        d.sm.request_freeze_toggle()
        d.feed(OPEN_PALM, 1)
        self.assertEqual(d.sm.state, State.FROZEN)
        d.sm.request_freeze_toggle()
        d.feed(OPEN_PALM, 1)
        self.assertEqual(d.count("freeze"), 2)
        # telapak masih terbuka sejak lama -> langsung masuk mode lagi
        self.assertEqual(d.sm.state, State.CURSOR_ACTIVE)


class CursorMapperTests(unittest.TestCase):
    def test_region_corners_map_to_screen_corners(self):
        cfg = Config()
        m = CursorMapper(cfg, 1920, 1080)
        x0, y0, x1, y1 = cfg.active_region
        self.assertEqual(m.map(x0, y0, 0.0), (0, 0))
        m.reset()
        self.assertEqual(m.map(x1, y1, 0.0), (1919, 1079))
        m.reset()
        self.assertEqual(m.map(-1, 2, 0.0), (0, 1079))   # clamp di luar region

    def test_gap_resets_filter(self):
        m = CursorMapper(Config(), 1000, 1000)
        m.map(0.5, 0.45, 0.0)
        x, _ = m.map(0.8, 0.45, 5.0)                      # jeda panjang: tanpa smoothing
        self.assertEqual(x, 999)


if __name__ == "__main__":
    unittest.main()
