import contextlib
import io
import unittest
from unittest.mock import patch

import project3


def run_program(*lines):
    source = io.StringIO('\n'.join(lines) + '\n.\n')
    output = io.StringIO()

    with patch('sys.stdin', source), contextlib.redirect_stdout(output):
        project3.main()

    return output.getvalue().split()


class TestProgramControlFlow(unittest.TestCase):
    def test_labeled_statement_runs_normally(self):
        output = run_program('START: LET A 5', 'PRINT A')
        self.assertEqual(output, ['5'])

    def test_GOTO_label_repeats_a_loop(self):
        output = run_program(
            'LET N 3', 'LET Z 0',
            'LOOP: PRINT N', 'SUB N 1', 'GOTO LOOP IF N > Z')
        self.assertEqual(output, ['3', '2', '1'])

    def test_GOSUB_label_and_RETURN_skip_no_lines(self):
        output = run_program(
            'GOSUB SHOW', 'PRINT 2', 'END',
            'SHOW: PRINT 1', 'RETURN')
        self.assertEqual(output, ['1', '2'])

    def test_relative_GOSUB_returns_to_the_following_line(self):
        output = run_program(
            'GOSUB 3', 'PRINT 2', 'END',
            'PRINT 1', 'RETURN')
        self.assertEqual(output, ['1', '2'])

    def test_false_conditional_GOSUB_continues_with_next_line(self):
        output = run_program(
            'LET A 1', 'LET B 2',
            'GOSUB SHOW IF A > B', 'PRINT A', 'END',
            'SHOW: PRINT B', 'RETURN')
        self.assertEqual(output, ['1'])

    def test_conditions_accept_literals_and_equality_operators(self):
        output = run_program(
            'LET A 1',
            'GOTO SKIP IF A <> 1', 'PRINT 2',
            'SKIP: GOTO DONE IF A = 1', 'PRINT 3',
            'DONE: PRINT 4')
        self.assertEqual(output, ['2', '4'])


if __name__ == '__main__':
    unittest.main()
