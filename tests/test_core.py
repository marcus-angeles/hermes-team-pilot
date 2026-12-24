import unittest

from textkit.core import char_count, word_count


class WordCountTests(unittest.TestCase):
    def test_counts_words(self):
        self.assertEqual(word_count("the quick  brown fox"), 4)

    def test_empty(self):
        self.assertEqual(word_count(""), 0)


class CharCountTests(unittest.TestCase):
    def test_with_spaces(self):
        self.assertEqual(char_count("a b"), 3)

    def test_without_spaces(self):
        self.assertEqual(char_count(" a b\n", include_spaces=False), 2)


if __name__ == "__main__":
    unittest.main()
