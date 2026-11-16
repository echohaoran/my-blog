import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "migrate-blog-images.py"
spec = importlib.util.spec_from_file_location("migrate_blog_images", SCRIPT)
migration = importlib.util.module_from_spec(spec)
spec.loader.exec_module(migration)


class MigrationTargetTests(unittest.TestCase):
    def test_duplicate_basename_gets_content_hash_suffix(self):
        import tempfile
        with tempfile.NamedTemporaryFile(dir=migration.ROOT, suffix=".png") as image:
            image.write(b"image bytes")
            image.flush()
            used = {"my-blog/" + Path(image.name).name}
            target = migration.key_for(str(Path(image.name).relative_to(migration.ROOT)), used)
        self.assertRegex(target, r"^my-blog/tmp[^/]+-[0-9a-f]{12}\.png$")
        self.assertNotIn(target, used)

    def test_content_identical_can_share_existing_target_only_after_match(self):
        same = {"ContentLength": 3, "ContentType": "image/png", "ETag": '"abc"'}
        different = {"ContentLength": 3, "ContentType": "image/jpeg", "ETag": '"xyz"'}
        self.assertTrue(migration.head_matches(same, 3, "image/png", "abc"))
        self.assertFalse(migration.head_matches(different, 3, "image/png", "abc"))

    def test_hash_suffixed_target_is_stable_and_collision_safe(self):
        digest = migration.content_hash(b"image bytes")
        first = migration.unique_target("a/picture.webp", digest, set())
        self.assertEqual(first, migration.unique_target("a/picture.webp", digest, set()))
        second = migration.unique_target("a/picture.webp", digest, {first})
        self.assertNotEqual(first, second)
        self.assertIn(digest[:12], first)


if __name__ == "__main__":
    unittest.main()
