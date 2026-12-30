def is_balanced(expression):

    stack = []

    brackets = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in expression:

        if char in "({[":
            stack.append(char)

        elif char in ")}]":

            if not stack:
                return False

            top = stack.pop()

            if top != brackets[char]:
                return False

    return len(stack) == 0


# Examples

print(is_balanced("{[()]}"))
print(is_balanced("([)]"))
print(is_balanced("((())"))
print(is_balanced("()"))
