import unittest
from grin import *
class Token:
    def __init__(self, text):
        self._text = text

    def text(self):
        return self._text

class TestJumps(unittest.TestCase):

    def test_GOTO_function(self):
        line = [Token(""), Token("label1")]
        labels = {"label1": 5}
        line_number = 1
        variables = {}

        new_line_number, _ = GOTO_function(line, labels, line_number, variables)
        self.assertEqual(new_line_number, 4)

    def test_GOTO_function_conditional_true(self):
        line = [Token(""), Token("IF"), Token("a"), Token(">"), Token("b"), Token("label1")]
        labels = {"label1": 5}
        line_number = 1
        variables = {"a": 2, "b": 1}

        new_line_number, _ = GOTO_function(line, labels, line_number, variables)
        self.assertEqual(new_line_number, 4)

    def test_GOTO_function_conditional_false(self):
        line = [Token(""), Token("IF"), Token("a"), Token("<"), Token("b"), Token("label1")]
        labels = {"label1": 5}
        line_number = 1
        variables = {"a": 2, "b": 1}

        new_line_number, _ = GOTO_function(line, labels, line_number, variables)
        self.assertEqual(new_line_number, 1)

    def test_GOSUB_function(self):
        parsed_line = [Token(""), Token("label1")]
        return_stack = []
        labels = {"label1": 5}
        line_number = 1
        variables = {}

        new_line_number, new_return_stack, _ = GOSUB_function(line_number, parsed_line, return_stack, labels, variables)
        self.assertEqual(new_line_number, 5)
        self.assertEqual(new_return_stack, [1])

    def test_GOSUB_function_conditional_true(self):
        parsed_line = [Token(""), Token("IF"), Token("a"), Token(">"), Token("b"), Token("label1")]
        return_stack = []
        labels = {"label1": 5}
        line_number = 1
        variables = {"a": 2, "b": 1}

        new_line_number, new_return_stack, _ = GOSUB_function(line_number, parsed_line, return_stack, labels, variables)
        self.assertEqual(new_line_number, 5)
        self.assertEqual(new_return_stack, [1])

    def test_GOSUB_function_conditional_false(self):
        parsed_line = [Token(""), Token("IF"), Token("a"), Token("<"), Token("b"), Token("label1")]
        return_stack = []
        labels = {"label1": 5}
        line_number = 1
        variables = {"a": 2, "b": 1}

        new_line_number, new_return_stack, _ = GOSUB_function(line_number, parsed_line, return_stack, labels, variables)
        self.assertEqual(new_line_number, 1)
        self.assertEqual(new_return_stack, [])


if __name__ == '__main__':
    unittest.main()