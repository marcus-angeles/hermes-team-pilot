import os
import tempfile
import unittest

from textkit.stats import load_stopwords, top_content_words, top_words


class StopwordsFileMixin:
    def write_file(self, content: str) -> str:
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write(content)
        self.addCleanup(os.unlink, f.name)
        return f.name


class TopWordsTests(unittest.TestCase):
    TEXT = "b a a c a b"

    def test_most_common_first(self):
        self.assertEqual(top_words(self.TEXT, 2)[0], ("a", 3))

    def test_returns_n_items(self):
        self.assertEqual(top_words(self.TEXT, 1), [("a", 3)])
        self.assertEqual(len(top_words(self.TEXT, 3)), 3)
        self.assertEqual(top_words("a b", 1), [("a", 1)])

    def test_fewer_words_than_n(self):
        self.assertEqual(len(top_words("a b", 5)), 2)

    def test_non_positive_n_returns_empty(self):
        self.assertEqual(top_words(self.TEXT, 0), [])
        self.assertEqual(top_words(self.TEXT, -1), [])


class StopwordsTests(StopwordsFileMixin, unittest.TestCase):
    def test_loads_list(self):
        self.assertEqual(load_stopwords(self.write_file('["the", "a"]')), ["the", "a"])

    def test_malformed_content_raises_value_error(self):
        for content in ["", "the, and", "not a list", "[", '{"the": 1}', "[1, 2]"]:
            with self.subTest(content=content), self.assertRaises(ValueError):
                load_stopwords(self.write_file(content))

    def test_code_in_file_is_not_executed(self):
        tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(tmpdir.cleanup)
        marker = os.path.join(tmpdir.name, "marker")
        payload = f"[__import__('os').getcwd(), open({marker!r}, 'w').close()]"
        with self.assertRaises(ValueError):
            load_stopwords(self.write_file(payload))
        self.assertFalse(os.path.exists(marker))
        with self.assertRaises(ValueError):
            load_stopwords(self.write_file("[__import__('os').getcwd()]"))


class TopContentWordsTests(StopwordsFileMixin, unittest.TestCase):
    TEXT = "the cat and the dog and the bird"

    def test_stopwords_filtered(self):
        path = self.write_file('["the", "and"]')
        result = top_content_words(self.TEXT, path, 3)
        self.assertEqual(result, [("cat", 1), ("dog", 1), ("bird", 1)])

    def test_count_matches_n(self):
        path = self.write_file('["the"]')
        self.assertEqual(top_content_words(self.TEXT, path, 1), [("and", 2)])
        self.assertEqual(len(top_content_words(self.TEXT, path, 3)), 3)

    def test_bad_stopwords_file_raises(self):
        with self.assertRaises(ValueError):
            top_content_words(self.TEXT, self.write_file("nope"), 3)


if __name__ == "__main__":
    unittest.main()
