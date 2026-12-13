import unittest

from ad3ya.render import build_ffmpeg_command


class RenderCommandTests(unittest.TestCase):
    def test_command_keeps_source_audio_stream_and_vertical_canvas(self):
        command = build_ffmpeg_command("scene.mp4", "voice.m4a", "text.png", "out.mp4")
        self.assertIn("-c:a", command)
        self.assertEqual(command[command.index("-c:a") + 1], "copy")
        self.assertIn("scale=1080:1920:force_original_aspect_ratio=increase", command[command.index("-filter_complex") + 1])
        self.assertEqual(command[command.index("-map") + 1], "[v]")
        self.assertEqual(command[command.index("-map", command.index("-map") + 1) + 1], "1:a:0")

    def test_command_does_not_add_music_or_audio_filters(self):
        command = build_ffmpeg_command("scene.mp4", "voice.m4a", "text.png", "out.mp4")
        self.assertNotIn("-af", command)
        self.assertNotIn("-filter:a", command)
        self.assertNotIn("amix", " ".join(command))


if __name__ == "__main__":
    unittest.main()
