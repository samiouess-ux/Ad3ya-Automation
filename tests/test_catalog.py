import unittest

from ad3ya.catalog import validate_catalogues, validate_dua


class CatalogueValidationTests(unittest.TestCase):
    def test_general_dua_cannot_claim_prophetic_attribution(self):
        item = {"id": "g1", "type": "general", "text_ar": "دعاء تجريبي", "attributed_to_prophet": True}
        self.assertTrue(any("must not be attributed" in error for error in validate_dua(item)))

    def test_sunnah_requires_source_and_verification(self):
        item = {"id": "s1", "type": "sunnah", "text_ar": "نص تجريبي"}
        errors = validate_dua(item)
        self.assertTrue(any("source reference" in error for error in errors))
        self.assertTrue(any("verified" in error for error in errors))

    def test_empty_catalogues_are_valid_but_do_not_supply_content(self):
        self.assertEqual(validate_catalogues([], [], []), [])

    def test_unlicensed_scene_is_rejected(self):
        scene = {"id": "v1", "path": "scene.mp4", "license": "unknown", "source_url": "https://example.org", "reuse_allowed": False}
        errors = validate_catalogues([], [], [scene])
        self.assertTrue(any("reuse permission" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
