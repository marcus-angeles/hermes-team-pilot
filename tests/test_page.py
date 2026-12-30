"""The page ``count-words.html`` must count like the command and stay offline."""

import re
import sys
import unittest
from pathlib import Path

PAGE = (Path(__file__).parent.parent / "count-words.html").read_text(encoding="utf-8")


class PageTest(unittest.TestCase):
    def test_splits_on_the_same_characters_as_python(self):
        # The character class uses only escapes that mean the same in Python and JavaScript.
        spaces = re.compile(re.search(r"const SPACES = /(.+)/;", PAGE).group(1))
        for code in range(sys.maxunicode + 1):
            char = chr(code)
            self.assertEqual(bool(spaces.fullmatch(char)), char.isspace(), hex(code))

    def test_blocks_network_requests(self):
        self.assertIn("default-src 'none'", PAGE)


if __name__ == "__main__":
    unittest.main()
