import os
import tempfile
import unittest

from textkit.io import read_text


class ReadTextTests(unittest.TestCase):
    def test_reads_file(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write("hello world\n")
        try:
            self.assertEqual(read_text(f.name), "hello world")
        finally:
            os.unlink(f.name)


if __name__ == "__main__":
    unittest.main()
