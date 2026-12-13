import unittest

from ad3ya.metadata import validate_publish_metadata


class PublishMetadataTests(unittest.TestCase):
    def test_valid_vertical_video_metadata_with_arabic_and_latin_hashtags(self):
        self.assertEqual(validate_publish_metadata("دعاء اليوم", ["#دعاء", "#ذكر", "#اسلام", "#Dua", "#Islam"], 1080, 1920, False), [])

    def test_rejects_wrong_hashtag_count(self):
        errors = validate_publish_metadata("caption", ["#Dua"], 1080, 1920, False)
        self.assertTrue(any("exactly five" in error for error in errors))

    def test_rejects_non_vertical_ratio_and_music(self):
        errors = validate_publish_metadata("caption", ["#a", "#b", "#c", "#d", "#e"], 1920, 1080, True)
        self.assertTrue(any("9:16" in error for error in errors))
        self.assertTrue(any("music" in error for error in errors))

    def test_rejects_duplicate_hashtags(self):
        errors = validate_publish_metadata("caption", ["#a", "#b", "#c", "#d", "#d"], 1080, 1920, False)
        self.assertTrue(any("unique" in error for error in errors))

    def test_rejects_hashtag_with_spaces_or_punctuation(self):
        errors = validate_publish_metadata("caption", ["#دعاء اليوم", "#b", "#c", "#d", "#e"], 1080, 1920, False)
        self.assertTrue(any("valid single-token" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
