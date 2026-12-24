import unittest
from unittest import mock

from textkit.core import char_count, reading_time, sentence_count, word_count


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


class ReadingTimeTests(unittest.TestCase):
    def test_no_words_is_zero(self):
        self.assertEqual(reading_time(""), 0)
        self.assertEqual(reading_time("   \n\t "), 0)

    def test_one_word_is_one_minute(self):
        self.assertEqual(reading_time("hello"), 1)

    def test_default_wpm_boundaries(self):
        self.assertEqual(reading_time("w " * 200), 1)
        self.assertEqual(reading_time("w " * 201), 2)
        self.assertEqual(reading_time("w " * 400), 2)
        self.assertEqual(reading_time("w " * 401), 3)

    def test_custom_wpm(self):
        self.assertEqual(reading_time("w " * 100, wpm=50), 2)
        self.assertEqual(reading_time("w " * 101, wpm=50), 3)

    def test_invalid_wpm_raises(self):
        for bad in (0, -1, 1.5, 200.0, "200", None, True, False):
            with self.subTest(wpm=bad):
                with self.assertRaises(ValueError):
                    reading_time("some words", wpm=bad)

    def test_wpm_validated_before_empty_text(self):
        with self.assertRaises(ValueError):
            reading_time("", wpm=0)

    def test_uses_word_count(self):
        with mock.patch("textkit.core.word_count", return_value=450) as wc:
            self.assertEqual(reading_time("ignored"), 3)
        wc.assert_called_once_with("ignored")

    def test_exported_from_package(self):
        import textkit

        self.assertIs(textkit.reading_time, reading_time)
        self.assertIn("reading_time", textkit.__all__)


if __name__ == "__main__":
    unittest.main()
