import unittest

from counter import count_text


class CountTextTest(unittest.TestCase):
    def test_counts_text(self):
        lines, words, characters = count_text("Hello world\nPython")
        self.assertEqual(lines, 2)
        self.assertEqual(words, 3)
        self.assertEqual(characters, 18)

    def test_empty_text(self):
        self.assertEqual(count_text(""), (0, 0, 0))


if __name__ == "__main__":
    unittest.main()
