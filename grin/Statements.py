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



def RETURN_function(return_stack):
    if return_stack:
        line_number = return_stack.pop()  # just restore the line number
        return line_number
    else:
        raise RuntimeError("RETURN statement with no preceding GOSUB.")