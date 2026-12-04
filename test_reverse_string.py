import unittest
from reverse_string import reverse_string


class TestReverseString(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(reverse_string("abc"), "cba")

    def test_empty(self):
        self.assertEqual(reverse_string(""), "")

    def test_single_char(self):
        self.assertEqual(reverse_string("a"), "a")

    def test_palindrome(self):
        self.assertEqual(reverse_string("racecar"), "racecar")

    def test_with_spaces(self):
        self.assertEqual(reverse_string("hello world"), "dlrow olleh")


if __name__ == "__main__":
    unittest.main()
