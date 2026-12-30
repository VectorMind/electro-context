import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from electro_context.host_inventory import size


class SizeTest(unittest.TestCase):
    @unittest.skipUnless(os.name == "nt", "directory junctions exist only on Windows")
    def test_a_junction_to_the_parent_is_not_followed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sdk"
            root.mkdir()
            (root / "a.bin").write_bytes(b"x" * 10)
            link = root / "loop"
            subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(root)], check=True, capture_output=True)
            try:
                self.assertEqual(size(root), 10)
            finally:
                os.rmdir(link)


if __name__ == "__main__":
    unittest.main()
