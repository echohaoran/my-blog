import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECHECK = ROOT / "scripts" / "recheck-r2-targets.py"
spec = importlib.util.spec_from_file_location("recheck_r2_targets", RECHECK)
recheck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(recheck)


class R2VerificationTests(unittest.TestCase):
    def test_magic_detection_ignores_filename_extension(self):
        self.assertEqual(recheck.identify(b"\xff\xd8\xff\xe0"), "jpeg")
        self.assertEqual(recheck.identify(b"RIFFxxxxWEBP"), "webp")
        self.assertEqual(recheck.identify(b"\x89PNG\r\n\x1a\n"), "png")
        self.assertEqual(recheck.identify(b"GIF89a"), "gif")
        self.assertIsNone(recheck.identify(b"not an image"))

    def test_canonical_manifest_is_fully_reconciled(self):
        canonical = json.loads((ROOT / "r2-image-canonical-manifest.json").read_text())
        merged = json.loads((ROOT / "r2-image-merged-verification.json").read_text())
        rechecked = json.loads((ROOT / "r2-image-targeted-recheck.json").read_text())
        self.assertEqual(merged["canonical_sha256"], canonical["canonical_sha256"])
        self.assertEqual(rechecked["canonical_sha256"], canonical["canonical_sha256"])
        verified = set(merged["success_targets"])
        verified.update(x["target"] for x in rechecked["results"] if x["http_status"] == 200 and x["magic_format"] and x["sha256_matches"] is True)
        self.assertEqual(verified, {x["target"] for x in canonical["targets"]})
        self.assertEqual((merged["success_count"], merged["failure_count"], merged["missing_count"]), (1103, 43, 0))
        self.assertEqual(rechecked["exact_sha256"], 43)

    def test_production_references_are_fully_verified(self):
        production = json.loads((ROOT / "r2-image-production-audit.json").read_text())
        self.assertTrue(production["production_ok"])
        self.assertEqual(production["canonical_unverified"], [])
        self.assertEqual(production["unverified_image_keys"], [])
        self.assertEqual(production["image_page_failures"], [])
        self.assertEqual(production["pages_with_image_references"], 428)

    def test_local_targets_match_source_hashes(self):
        report = json.loads((ROOT / "r2-image-local-target-verification.json").read_text())
        self.assertEqual(report["checked"], 7)
        self.assertEqual(report["success"], 7)
        self.assertEqual(report["failure"], 0)
        self.assertTrue(all(x["sha256_matches"] for x in report["results"]))

    def test_cleanup_requires_deployment_confirmation(self):
        state_before = (ROOT / "r2-image-migration-state.json").read_bytes()
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "migrate-blog-images.py"), "cleanup"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--deployed confirmation required", result.stdout)
        self.assertEqual(state_before, (ROOT / "r2-image-migration-state.json").read_bytes())


if __name__ == "__main__":
    unittest.main()
