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