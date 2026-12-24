import os
import tempfile
import unittest

from textkit.stats import load_stopwords, top_words


class TopWordsTests(unittest.TestCase):
    def test_most_common_first(self):
        self.assertEqual(top_words("b a a c a b", 2)[0], ("a", 3))


class StopwordsTests(unittest.TestCase):
    def test_loads_list(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write('["the", "a"]')
        try:
            self.assertEqual(load_stopwords(f.name), ["the", "a"])
        finally:
            os.unlink(f.name)


if __name__ == "__main__":
    unittest.main()
