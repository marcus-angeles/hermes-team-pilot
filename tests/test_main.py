import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class CommandTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name

    def _run(self, path):
        return subprocess.run(
            [sys.executable, "-m", "textkit", path], cwd=ROOT, capture_output=True, text=True
        )

    def _count(self, content: bytes):
        path = os.path.join(self.dir, "a b.txt")
        with open(path, "wb") as f:
            f.write(content)
        result = self._run(path)
        return result.returncode, result.stdout.strip()

    def test_counts_words(self):
        self.assertEqual(self._count(b"the quick  brown fox"), (0, "4"))

    def test_empty_file(self):
        self.assertEqual(self._count(b""), (0, "0"))

    def test_byte_order_mark_is_not_a_word(self):
        self.assertEqual(self._count(b"\xef\xbb\xbf"), (0, "0"))

    def test_unreadable_paths_give_one_sentence(self):
        bad = os.path.join(self.dir, "latin1.txt")
        with open(bad, "wb") as f:
            f.write(b"caf\xe9")
        for path in (os.path.join(self.dir, "missing.txt"), self.dir, bad):
            with self.subTest(path=path):
                result = self._run(path)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertEqual(result.stderr, f"Could not read {path} as a UTF-8 text file.\n")


if __name__ == "__main__":
    unittest.main()
