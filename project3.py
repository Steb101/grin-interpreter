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

    line_number = 0
    while True:
        line = sys.stdin.readline()
        if line.strip() == ".":
            break
        parsed_line = list(grin.parse([line]))

        # Check for label at the end of the line
        if parsed_line[0][-1].text().endswith(':'):
            labels[parsed_line[0][-1].text().rstrip(':')] = line_number
            parsed_line[0] = parsed_line[0][:-1]  # Remove the label from the line

        lines.append(parsed_line[0])  # store for later execution
        line_number += 1

    line_number = 0
    while line_number < len(lines):
        parsed_line = lines[line_number]
        token_iter = iter(parsed_line)

        for token in token_iter:
            if token.text() == 'LET':
                variables = let_function(parsed_line, variables)
            elif token.text() == "PRINT":
                var_to_print = next(token_iter).text()
                if var_to_print in variables:
                    print(variables[var_to_print])
                else:
                    print(var_to_print.strip('"'))
            elif token.text() == "INNUM":
                variables = INNUM_function(parsed_line, variables)
            elif token.text() == "INSTR":
                variables = INSTR_function(parsed_line, variables)
            elif token.text() == "ADD":
                variables = ADD_function(parsed_line, variables)
            elif token.text() == "SUB":
                variables = SUB_function(parsed_line, variables)
            elif token.text() == "MULT":
                variables = MULT_function(parsed_line, variables)
            elif token.text() == "DIV":
                variables = DIV_function(parsed_line, variables)
            elif token.text() == "GOTO":
                line_number, variables = GOTO_function(parsed_line, labels, line_number, variables)
                break  # Break out of the token loop to start from the GOTO line

        line_number += 1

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
        value = input("Enter Number: ")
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
    value = input("Enter String: ")
    variables[var] = value
    return variables


def ADD_function(line, variables):
    var = line[1].text()
    value = line[2].text()

    # If value is a variable in variables, get its value
    if value in variables:
        value = variables[value]

    # If value is a literal number, convert it
    else:
        try:
            value = float(value)
            if value.is_integer():
                value = int(value)
        except ValueError:
            value = str(value.strip('"'))

    # If var is not in variables, raise an error
    if var not in variables:
        raise ValueError("Variable not defined.")

    # Perform addition operation based on operand types
    if isinstance(variables[var], str) and isinstance(value, str):
        variables[var] += value
    elif isinstance(variables[var], (int, float)) and isinstance(value, (int, float)):
        variables[var] += value
    else:
        raise TypeError("Incompatible types for addition.")

    return variables


def SUB_function(line, variables):
    var = line[1].text()
    value = line[2].text()

    # If value is a variable in variables, get its value
    if value in variables:
        value = variables[value]

    # If value is a literal number, convert it
    else:
        try:
            value = float(value)
            if value.is_integer():
                value = int(value)
        except ValueError:
            raise ValueError("Invalid number.")

    # If var is not in variables, raise an error
    if var not in variables:
        raise ValueError("Variable not defined.")

    # Perform subtraction operation based on operand types
    if isinstance(variables[var], (int, float)) and isinstance(value, (int, float)):
        variables[var] -= value
    else:
        raise TypeError("Incompatible types for subtraction.")

    return variables



def MULT_function(line, variables):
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
            if not isinstance(value, str):
                raise ValueError("Invalid number or string.")

    if var not in variables:
        raise ValueError("Variable not defined.")

    if isinstance(variables[var], (int, float)) and isinstance(value, (int, float)):
        variables[var] *= value
    elif isinstance(variables[var], str) and isinstance(value, int):
        variables[var] *= value
    else:
        raise TypeError("Incompatible types for multiplication.")

    return variables


def DIV_function(line, variables):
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
            raise ValueError("Invalid number.")

    if var not in variables:
        raise ValueError("Variable not defined.")

    if isinstance(variables[var], (int, float)) and isinstance(value, (int, float)):
        if value == 0:
            raise ZeroDivisionError("Division by zero.")
        variables[var] /= value
        if variables[var].is_integer():
            variables[var] = int(variables[var])
    else:
        raise TypeError("Incompatible types for division.")

    return variables



def GOTO_function(line, labels, line_number, variables):
    label = line[1].text()

    # Check for conditional GOTO
    if label == "IF":
        value1 = line[2].text()
        op = line[3].text()
        value2 = line[4].text()
        label = line[5].text()

        if not eval(f"{variables[value1]} {op} {variables[value2]}"):
            return line_number, variables

    if label in labels:
        line_number = labels[label] - 1
        return line_number, variables
    return line_number, variables


if __name__ == '__main__':
    main()

