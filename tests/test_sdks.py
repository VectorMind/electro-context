import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from electro_context import sdks


class SdksTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "sdk"
        (self.root / "acme" / "tools").mkdir(parents=True)
        (self.root / "acme" / "tools" / "a.bin").write_bytes(b"x" * 50_000_000)
        (self.root / "old").mkdir()

    def test_scan_reads_versions_and_size(self):
        (self.root / "acme" / "sdk.json").write_text('{"Acme SDK": "v1.2"}')
        acme, old = sdks.scan(self.root)
        self.assertEqual((acme["vendor"], acme["gb"], sdks.versions_text(acme)), ("acme", 0.05, "Acme SDK v1.2"))
        self.assertEqual((old["gb"], sdks.versions_text(old)), (0, "not recorded"))

    def test_no_folder_gives_no_vendors(self):
        self.assertEqual(sdks.scan(self.root / "missing"), [])

    @unittest.skipUnless(os.name == "nt", "directory junctions exist only on Windows")
    def test_a_junction_to_the_parent_is_not_followed(self):
        link = self.root / "loop"
        before = sdks.disk_size(self.root)
        subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(self.root)], check=True, capture_output=True)
        try:
            self.assertEqual(sdks.disk_size(self.root), before)
        finally:
            os.rmdir(link)

    def test_index_covers_every_state_of_a_computer(self):
        row = {"vendor": "acme", "versions": {"Acme SDK": "v1.2"}, "gb": 1.5, "parts": []}
        new = {"host": "new", "written": "2026-12-30T16:00", "sdks": [
            {"where": "Windows", "folder": "C:/sdk", "vendors": [row]}, {"where": "WSL Ubuntu", "folder": "~/sdk", "vendors": None, "disk_file_gb": 20}]}
        text = "\n".join(sdks.index([new, {"host": "old", "written": "2026-12-19T20:22"}]))
        self.assertIn("| new | Windows, `C:/sdk` | acme | Acme SDK v1.2 | 1.50 GB |", text)
        self.assertIn("WSL Ubuntu: could not be read", text)
        self.assertIn("**old**: written on 2026-12-19, before SDKs were measured", text)


if __name__ == "__main__":
    unittest.main()
