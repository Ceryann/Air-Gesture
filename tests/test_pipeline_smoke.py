"""Smoke test pipeline end-to-end tanpa kamera/MediaPipe: landmark sintetis -> backend dry-run."""
import unittest

from gesture_core.backends import DryRunBackend
from gesture_core.config import Config
from gesture_core.pipeline import Pipeline
from gesture_core.types import LandmarkFrame
from tests.synth import make_hand


def n(be, kind, *rest):
    return sum(1 for c in be.calls if c[0] == kind and c[1:] == rest)


class PipelineSmoke(unittest.TestCase):
    def feed(self, p, hand, k, t0):
        for i in range(k):
            t = t0 + i / 30
            hands = [hand] if hand is not None else []
            p.process(LandmarkFrame(int(t * 1000), hands, ["Right"] * len(hands), t_capture=t, t_landmarks=t))
        return t0 + k / 30

    def test_full_flow(self):
        be = DryRunBackend((1920, 1080))
        p = Pipeline(Config(preview=False), be)
        t = 100.0
        t = self.feed(p, make_hand(), 8, t)                             # telapak singkat: belum masuk mode
        self.assertFalse([c for c in be.calls if c[0] == "move"])
        t = self.feed(p, make_hand(), 20, t)                            # tahan: masuk mode, kursor bergerak
        self.assertTrue([c for c in be.calls if c[0] == "move"])
        t = self.feed(p, make_hand(pinch=True), 8, t)                   # pinch: tombol kiri turun
        self.assertEqual((n(be, "down", "left"), n(be, "up", "left")), (1, 0))
        t = self.feed(p, make_hand(), 20, t)                            # lepas: tombol naik
        self.assertEqual((n(be, "down", "left"), n(be, "up", "left")), (1, 1))
        t = self.feed(p, make_hand(pinch_middle=True), 8, t)            # klik kanan sekali
        self.assertEqual(n(be, "click", "right"), 1)
        t = self.feed(p, make_hand(), 20, t)
        # dua jari, lalu angkat 0.12 tinggi frame -> scroll positif
        t = self.feed(p, make_hand(True, True, False, False, thumb=False), 8, t)
        n0 = len(be.calls)
        t = self.feed(p, make_hand(True, True, False, False, thumb=False, dy=-0.12), 15, t)
        sc = [c for c in be.calls[n0:] if c[0] == "scroll"]
        self.assertTrue(sc and all(c[1] > 0 for c in sc))
        # freeze via shaka 2.2 s
        t = self.feed(p, make_hand(False, False, False, True, thumb=True), 70, t)
        n1 = len(be.calls)
        self.feed(p, make_hand(), 30, t)
        self.assertEqual(len(be.calls), n1)                             # frozen: tidak ada output

    def test_fist_exit_then_gestures_ignored(self):
        be = DryRunBackend()
        p = Pipeline(Config(preview=False), be)
        t = self.feed(p, make_hand(), 20, 0.0)
        t = self.feed(p, make_hand(False, False, False, False, thumb=False), 25, t)   # kepalan: keluar mode
        n0 = len(be.calls)
        self.feed(p, make_hand(pinch=True), 15, t)
        self.assertEqual(len(be.calls), n0)

    def test_latency_stats_collected(self):
        p = Pipeline(Config(preview=False), DryRunBackend())
        self.feed(p, make_hand(), 100, 0.0)                             # memicu report() sekali, tanpa error


if __name__ == "__main__":
    unittest.main()
