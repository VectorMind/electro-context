import tempfile
import unittest
import zipfile
from pathlib import Path

from electro_context import file_copies, folder_moves, host_inventory


class Folders(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)
        for name, text in {"a/x.txt": "one", "a/sub/y.txt": "two", "b.txt": "three"}.items():
            p = self.dir / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)

    def tree(self):
        return {p.relative_to(self.dir).as_posix(): p.read_text() for p in self.dir.rglob("*.txt")}

    def test_move_again_and_undo(self):
        before, journal = self.tree(), self.dir / "moves.jsonl"
        moves = [(self.dir / "a", self.dir / "new/a"), (self.dir / "b.txt", self.dir / "new/b.txt")]
        self.assertEqual(folder_moves.move(moves, journal), 2)
        self.assertEqual(folder_moves.move(moves, journal), 0)
        self.assertIn("new/a/sub/y.txt", self.tree())
        self.assertEqual(folder_moves.undo(journal), 2)
        self.assertEqual(self.tree(), before)

    def test_nothing_moves_when_one_target_exists(self):
        before = self.tree()
        moves = [(self.dir / "a", self.dir / "c"), (self.dir / "a/x.txt", self.dir / "b.txt")]
        with self.assertRaises(ValueError):
            folder_moves.move(moves, self.dir / "moves.jsonl")
        self.assertEqual(self.tree(), before)

    def test_only_in_compares_content_with_folders_and_zips(self):
        (self.dir / "other").mkdir()
        (self.dir / "other/renamed.txt").write_text("one")
        with zipfile.ZipFile(self.dir / "kit.zip", "w") as z:
            z.writestr("deep/y.txt", "two")
        a = self.dir / "a"
        self.assertEqual([p.name for p in file_copies.only_in(a, [self.dir / "other"])], ["y.txt"])
        self.assertEqual(file_copies.only_in(a, [self.dir / "other", self.dir / "kit.zip"]), [])
        with self.assertRaises(FileNotFoundError):
            file_copies.only_in(a, [self.dir / "nowhere"])
        with self.assertRaises(ValueError):
            file_copies.only_in(a, [self.dir])


class Manifest(unittest.TestCase):
    def test_entries_in_both_forms(self):
        text = "a: {root: dev, path: X/a}\nb:\n  root: dev\n  path: X/b\n  nested:\n    path: ~/other\nc: text\n"
        self.assertEqual(list(host_inventory.entries(text)), [("a", "dev", "X/a"), ("b", "dev", "X/b")])


if __name__ == "__main__":
    unittest.main()
