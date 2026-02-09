def check_bracket_balance(s):
    stack = Stack()  # проверяем баланс скобок в строке.
    closing_brackets = {")": "(", "}": "{", "]": "["}
    opening_brackets = {"(": ")", "{": "}", "[": "}"}

    for char in s:
        if char in opening_brackets:
            stack.push(char)
        elif char in closing_brackets:
            if stack.peek()!= closing_brackets[char]:
                return False
            stack.pop()

    return stack.is_empty()