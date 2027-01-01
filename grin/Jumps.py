import operator


_COMPARISONS = {
    '=': operator.eq,
    '<>': operator.ne,
    '<': operator.lt,
    '<=': operator.le,
    '>': operator.gt,
    '>=': operator.ge,
}


def _operand(text, variables):
    if text in variables:
        return variables[text]
    if text.startswith('"'):
        return text.strip('"')
    # A variable that was never assigned counts as zero
    if text[0].isalpha():
        return 0
    return float(text)


def _condition_holds(value1, op, value2, variables):
    return _COMPARISONS[op](_operand(value1, variables), _operand(value2, variables))


def GOTO_function(line, labels, line_number, variables):
    label = line[1].text()

    # Check for conditional GOTO
    if label == "IF":
        value1 = line[2].text()
        op = line[3].text()
        value2 = line[4].text()
        label = line[5].text()

        if not _condition_holds(value1, op, value2, variables):
            return line_number, variables

    if label in labels:
        line_number = labels[label] - 1
        return line_number, variables
    return line_number, variables



def GOSUB_function(line_number, parsed_line, return_stack, labels, variables):
    token_iter = iter(parsed_line)
    next(token_iter)
    label = next(token_iter).text()
    skipped_gosub = False

    # Check for conditional GOSUB
    if label == "IF":
        value1 = next(token_iter).text()
        op = next(token_iter).text()
        value2 = next(token_iter).text()
        label = next(token_iter).text()

        if not _condition_holds(value1, op, value2, variables):
            skipped_gosub = True
        else:
            if label in labels:
                return_stack.append(line_number)
                line_number = labels[label]
            else:
                try:
                    relative_jump = int(label)
                    return_stack.append(line_number)
                    line_number += relative_jump - 1
                except ValueError:
                    print(f"Label {label} not found in labels and not a valid relative jump")
                    return line_number, return_stack, skipped_gosub
    else:
        if label in labels:
            return_stack.append(line_number)
            line_number = labels[label]
        else:
            try:
                relative_jump = int(label)
                return_stack.append(line_number)
                line_number += relative_jump - 1
            except ValueError:
                print(f"Label {label} not found in labels and not a valid relative jump")

    return line_number, return_stack, skipped_gosub
