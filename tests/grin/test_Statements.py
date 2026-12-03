import unittest
from unittest.mock import patch
from grin import *
class Token:
    def __init__(self, text):
        self._text = text

    def text(self):
        return self._text

class TestStatements(unittest.TestCase):
    def test_let_function(self):
        line = [Token(""), Token("a"), Token("10")]
        variables = {}

        new_variables = let_function(line, variables)
        self.assertEqual(new_variables["a"], 10)

    def test_RETURN_function(self):
        return_stack = [5, 10, 15]

        line_number = RETURN_function(return_stack)
        self.assertEqual(line_number, 15)
        self.assertEqual(return_stack, [5, 10])

    def test_RETURN_function_empty_stack(self):
        return_stack = []

        with self.assertRaises(RuntimeError):
            RETURN_function(return_stack)


class TestStatementsInputFunctions(unittest.TestCase):
    @patch('builtins.input', return_value='10')
    def test_INNUM_function(self, input):
        line = [Token(""), Token("a")]
        variables = {}

        new_variables = INNUM_function(line, variables)
        self.assertEqual(new_variables["a"], 10)

    @patch('builtins.input', return_value='test string')
    def test_INSTR_function(self, input):
        line = [Token(""), Token("a")]
        variables = {}

        new_variables = INSTR_function(line, variables)
        self.assertEqual(new_variables["a"], 'test string')



if __name__ == '__main__':
    unittest.main()