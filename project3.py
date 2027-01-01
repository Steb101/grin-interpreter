# project3.py
#
# ICS 33 Spring 2023
# Project 3: Why Not Smile?
#
# The main module that executes your Grin interpreter.
#
# WHAT YOU NEED TO DO: You'll need to implement the outermost shell of your
# program here, but consider how you can keep this part as simple as possible,
# offloading as much of the complexity as you can into additional modules in
# the 'grin' package, isolated in a way that allows you to unit test them.

import grin
import sys


def main() -> None:
    variables = {}
    lines = []
    labels = {}
    return_stack = []

    line_number = 0
    while True:
        line = sys.stdin.readline()
        if line.strip() == ".":
            break
        parsed_line = list(grin.parse([line]))

        # A labeled line is "LABEL: STATEMENT"
        if len(parsed_line[0]) > 1 and parsed_line[0][1].kind() == grin.GrinTokenKind.COLON:
            labels[parsed_line[0][0].text()] = line_number
            parsed_line[0] = parsed_line[0][2:]

        statement = parsed_line[0]

        # The parser yields "GOTO target IF a < b", but the jump functions
        # expect the target after the condition
        if len(statement) > 2 and statement[2].kind() == grin.GrinTokenKind.IF:
            statement = [statement[0], *statement[2:], statement[1]]

        lines.append(statement)
        line_number += 1

    # GOSUB_function jumps to the index it is given, and the loop below then
    # advances by one, so it needs the index just before each label
    gosub_targets = {label: index - 1 for label, index in labels.items()}

    line_number = 0
    while line_number < len(lines):
        parsed_line = lines[line_number]
        token_iter = iter(parsed_line)

        for token in token_iter:
            if token.text() == 'LET':
                variables = grin.let_function(parsed_line, variables)
            elif token.text() == "PRINT":
                var_to_print = next(token_iter).text()
                if var_to_print in variables:
                    print(variables[var_to_print])
                else:
                    print(var_to_print.strip('"'))
            elif token.text() == "INNUM":
                variables = grin.INNUM_function(parsed_line, variables)
            elif token.text() == "INSTR":
                variables = grin.INSTR_function(parsed_line, variables)
            elif token.text() == "ADD":
                variables = grin.ADD_function(parsed_line, variables)
            elif token.text() == "SUB":
                variables = grin.SUB_function(parsed_line, variables)
            elif token.text() == "MULT":
                variables = grin.MULT_function(parsed_line, variables)
            elif token.text() == "DIV":
                variables = grin.DIV_function(parsed_line, variables)
            elif token.text() == "GOTO":
                line_number, variables = grin.GOTO_function(parsed_line, labels, line_number, variables)
                break
            elif token.text() == "GOSUB":
                line_number, return_stack, _ = grin.GOSUB_function(line_number, parsed_line, return_stack, gosub_targets, variables)
                continue
            elif token.text() == "RETURN":
                if return_stack:
                    line_number = grin.RETURN_function(return_stack)
                    break
            elif token.text() == "END":
                return

        line_number += 1





if __name__ == '__main__':
    main()