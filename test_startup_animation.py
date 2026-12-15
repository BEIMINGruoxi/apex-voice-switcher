"""启动动画的独立检查。不需要打开真实游戏或读取用户配置。"""
import sys
import unittest
from unittest.mock import Mock, patch

import apex_voice_switcher as app
import startup_animation as motion


class StartupTests(unittest.TestCase):
    def test_shared_edges_cover_exactly_one_window(self):
        for w, h in ((820, 612), (1025, 756), (1230, 908), (1640, 1208)):
            for seed in range(35):
                cells = list(motion._tiles(w, h, motion.Random(seed)))
                area2 = 0
                for (x, y), (a, b), (c, d) in cells:
                    area = (a-x)*(d-y) - (b-y)*(c-x)
                    self.assertGreater(area, 0)
                    area2 += area
                self.assertEqual(area2, 2*w*h)

    def test_end_frame_has_no_particle_or_tint(self):
        scene = motion._Scene(820, 612, 37)
        vertices = scene.frame(1.)
        # The two background triangles are followed by one face per piece.
        self.assertEqual(len(vertices), (6 + 3 * len(scene.shards))*8)
        for i in range(6*8, len(vertices), 8):
            x, y, u, v, r, g, b, a = vertices[i:i+8]
            self.assertAlmostEqual(u * scene.w, x, places=3)
            self.assertAlmostEqual(v * (scene.h + 1), y, places=3)
            self.assertEqual((r, g, b, a), (1., 1., 1., 1.))

    def test_reduced_motion_and_command_line(self):
        with patch.object(sys, 'platform', 'win32'):
            for args, allowed in ((['app'], False), (['app', '--no-animation'], True)):
                root = Mock()
                with patch.object(app, 'animations_enabled', return_value=allowed), patch.object(sys, 'argv', args):
                    self.assertFalse(app._prepare_startup(root))
                    root.attributes.assert_not_called()

    def test_capture_failure_preserves_fallback(self):
        root = Mock()
        root.winfo_width.return_value = 820
        root.winfo_height.return_value = 612
        fallback = Mock()
        with patch.object(motion, '_window_pixels', side_effect=OSError('not available')):
            motion.play(root, fallback)
        fallback.assert_called_once_with(root)

    def test_cleanup_is_idempotent(self):
        root = Mock()
        intro = motion._Intro(root)
        intro.surface = surface = Mock()
        intro.cover = cover = Mock()
        intro.timer = 'after#1'
        intro.close()
        intro.close()
        root.after_cancel.assert_called_once_with('after#1')
        surface.close.assert_called_once()
        cover.destroy.assert_called_once()

    def test_dismissal_does_not_trigger_actions(self):
        for key, result in [('Escape', 'break'), ('??', 'break'), ('F1', None)]:
            intro = motion._Intro(Mock())
            self.assertEqual(intro.skip(Mock(keysym=key)), result)
            self.assertTrue(intro.closed)


if __name__ == "__main__":
    unittest.main()
