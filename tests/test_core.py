import unittest

from textkit.core import char_count, sentence_count, word_count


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


class SentenceCountTests(unittest.TestCase):
    def test_mixed_terminators(self):
        self.assertEqual(sentence_count("One. Two! Three?"), 3)

    def test_terminator_run_is_one_sentence(self):
        self.assertEqual(sentence_count("Really?!"), 1)
        self.assertEqual(sentence_count("Wait... what?"), 2)

    def test_unterminated_text_is_one_sentence(self):
        self.assertEqual(sentence_count("no terminator here"), 1)
        self.assertEqual(sentence_count("Done. and more"), 2)

    def test_empty_and_whitespace_only(self):
        self.assertEqual(sentence_count(""), 0)
        self.assertEqual(sentence_count("   \n"), 0)

    def test_terminators_without_words(self):
        self.assertEqual(sentence_count("..."), 0)

    def test_exported_from_package(self):
        import textkit

        self.assertIs(textkit.sentence_count, sentence_count)
        self.assertIn("sentence_count", textkit.__all__)


if __name__ == "__main__":
    unittest.main()
