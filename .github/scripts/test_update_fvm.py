import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("update_fvm", Path(__file__).with_name("update-fvm.py"))
updater = importlib.util.module_from_spec(spec)
spec.loader.exec_module(updater)


class UpdateFvmTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "VERSION").write_text("4.3.2\n")
        (self.root / "sdkcraft.yaml").write_text(f'echo "{"a" * 64}  fvm.tar.gz" | sha256sum -c -\n')
        self.release = {
            "tag_name": "4.3.3",
            "assets": [{"name": "fvm-4.3.3-linux-x64.tar.gz", "digest": "sha256:" + "b" * 64}],
        }

    def test_updates_version_and_checksum(self):
        self.assertTrue(updater.update(self.root, self.release))
        self.assertEqual((self.root / "VERSION").read_text(), "4.3.3\n")
        self.assertIn("b" * 64, (self.root / "sdkcraft.yaml").read_text())

    def test_existing_or_older_release_does_not_change_files(self):
        for version in ("4.3.2", "4.3.1"):
            self.release["tag_name"] = version
            self.assertFalse(updater.update(self.root, self.release))
            self.assertEqual((self.root / "VERSION").read_text(), "4.3.2\n")

    def test_missing_digest_fails_without_changing_version(self):
        self.release["assets"][0]["digest"] = None
        with self.assertRaises(ValueError):
            updater.update(self.root, self.release)
        self.assertEqual((self.root / "VERSION").read_text(), "4.3.2\n")

    def test_prerelease_fails(self):
        self.release["prerelease"] = True
        with self.assertRaises(ValueError):
            updater.update(self.root, self.release)


if __name__ == "__main__":
    unittest.main()
