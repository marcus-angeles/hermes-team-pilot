import os
import tempfile
import unittest

from textkit.io import read_text


class ReadTextTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = self._tmp.name

    def _write(self, name: str, content: str) -> str:
        path = os.path.join(self.dir, name)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(content)
        return path

    def test_reads_file_with_trailing_newline(self):
        self.assertEqual(read_text(self._write("a.txt", "hello world\n")), "hello world\n")

    def test_no_trailing_newline_keeps_last_char(self):
        self.assertEqual(read_text(self._write("a.txt", "no newline")), "no newline")

    def test_multiline_and_trailing_blank_lines(self):
        self.assertEqual(read_text(self._write("a.txt", "a\nb\n\n")), "a\nb\n\n")

    def test_empty_file(self):
        self.assertEqual(read_text(self._write("a.txt", "")), "")

    def test_path_with_spaces(self):
        self.assertEqual(read_text(self._write("a b.txt", "spaced")), "spaced")

    def _chdir_to_tmp(self):
        old = os.getcwd()
        os.chdir(self.dir)
        self.addCleanup(os.chdir, old)

    def test_shell_metacharacter_path_has_no_side_effect(self):
        self._chdir_to_tmp()
        path = self._write("a; touch pwned", "safe")
        self.assertEqual(read_text(path), "safe")
        self.assertFalse(os.path.exists("pwned"))

    def test_injection_payload_in_path_is_not_executed(self):
        self._chdir_to_tmp()
        real = self._write("real.txt", "x")
        with self.assertRaises(OSError):
            read_text(f"{real}; echo X > pwned.txt")
        self.assertFalse(os.path.exists("pwned.txt"))

    def test_missing_file_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            read_text(os.path.join(self.dir, "missing.txt"))

    def test_non_ascii_content(self):
        text = "caf\u00e9 \u65e5\u672c\u8a9e \U0001f600\n"
        self.assertEqual(read_text(self._write("u.txt", text)), text)

    def test_crlf_preserved(self):
        self.assertEqual(read_text(self._write("c.txt", "a\r\nb\r\n")), "a\r\nb\r\n")


if __name__ == "__main__":
    unittest.main()
