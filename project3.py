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
    #code = [
    #    'LET MESSAGE "Hello Boo!"',
    #    'GOTO 10 IF A = 5',
    #    'LET B fine',
    #    "LET DE 2.3",
    #    "PRINT MESSAGE",
    #    'END'
   # ]

    variables = {}

    while True:
        line = sys.stdin.readline()
        if line.strip() == ".":
            break
        parsed_line = list(grin.parse([line]))
        for token in parsed_line[0]:
            if token.text() == 'LET':
                variables = let_function(parsed_line[0], variables)
            elif token.text() == "PRINT":
                var_to_print = parsed_line[0][1].text()
                if var_to_print in variables:
                    print(variables[var_to_print])
            elif token.text() == "INNUM":
                variables = INNUM_function(parsed_line[0], variables)
            elif token.text() == "INSTR":
                variables = INSTR_function(parsed_line[0], variables)



def let_function(line, variables):
    var = line[1].text()
    value = line[2].text()
    if value in variables:
        value = variables[value]
    else:
        try:
            value = float(value)
            if value.is_integer():
                value = int(value)
        except ValueError:
            value = str(value.strip('"'))
    variables[var] = value
    return variables


def INNUM_function(line, variables):
    var = line[1].text()
    while True:
        value = input()
        try:
            value = float(value)
            if value.is_integer():
                value = int(value)
            variables[var] = value
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
    return variables

def INSTR_function(line, variables):
    var = line[1].text()
    value = input()
    variables[var] = value
    return variables


if __name__ == '__main__':
    main()

