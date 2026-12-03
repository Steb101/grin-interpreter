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
    skipped_gosub = False

    line_number = 0
    while True:
        line = sys.stdin.readline()
        if line.strip() == ".":
            break
        parsed_line = list(grin.parse([line]))

        if parsed_line[0][-1].text().endswith(':'):
            labels[parsed_line[0][-1].text().rstrip(':')] = line_number
            parsed_line[0] = parsed_line[0][:-1]

        lines.append(parsed_line[0])
        line_number += 1

    line_number = 0
    while line_number < len(lines):
        parsed_line = lines[line_number]
        token_iter = iter(parsed_line)

        for token in token_iter:
            if skipped_gosub:
                if token.text() == "RETURN":
                    skipped_gosub = False
                continue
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
                line_number, return_stack, skipped_gosub = grin.GOSUB_function(line_number, parsed_line, return_stack, labels, variables)
                continue
            elif token.text() == "RETURN":
                if skipped_gosub:
                    skipped_gosub = False
                elif return_stack:
                    line_number = grin.RETURN_function(return_stack)
                    line_number += 1
                    break

        line_number += 1





if __name__ == '__main__':
    main()