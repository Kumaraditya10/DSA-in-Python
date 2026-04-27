#1. Remove Outermost Parentheses

def remove_outer_parentheses(s):
    result = []
    open_count = 0  # Counter for open parentheses

    for char in s:
        if char == '(':
            if open_count > 0:  # Only add to result if it's not the outermost parenthesis
                result.append(char)
            open_count += 1  # Increment open count for every '('
        else:  # char == ')'
            open_count -= 1  # Decrement open count for every ')'
            if open_count > 0:  # Only add to result if it's not the outermost parenthesis
                result.append(char)

    return ''.join(result)  # Join the list into a string and return