import unittest
from grin import *


class Token:
    def __init__(self, text):
        self._text = text

    def text(self):
        return self._text


class TestCalculations(unittest.TestCase):

    def test_ADD_function(self):
        line = [Token(""), Token("a"), Token("2")]
        variables = {"a": 3}
        result = ADD_function(line, variables)
        self.assertEqual(result, {"a": 5})

    def test_SUB_function(self):
        line = [Token(""), Token("a"), Token("2")]
        variables = {"a": 5}
        result = SUB_function(line, variables)
        self.assertEqual(result, {"a": 3})

    def test_MULT_function(self):
        line = [Token(""), Token("a"), Token("2")]
        variables = {"a": 3}
        result = MULT_function(line, variables)
        self.assertEqual(result, {"a": 6})

    def test_DIV_function(self):
        line = [Token(""), Token("a"), Token("2")]
        variables = {"a": 6}
        result = DIV_function(line, variables)
        self.assertEqual(result, {"a": 3})

    def test_DIV_zero_error(self):
        line = [Token(""), Token("a"), Token("0")]
        variables = {"a": 6}
        with self.assertRaises(ZeroDivisionError):
            DIV_function(line, variables)


if __name__ == '__main__':
    unittest.main()