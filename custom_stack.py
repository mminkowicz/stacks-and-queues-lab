def is_valid_parentheses(s: str) -> bool:
    """
    Return True if the string contains valid, balanced parentheses.
    Only (), {}, and [] are considered valid.

    Uses a stack (list) to track opening brackets. For each closing
    bracket, we pop the stack and verify it matches the expected opener.
    The string is valid only if every closer matches and the stack is
    empty at the end.
    """
    stack = []
    matching = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in '({[':
            stack.append(char)
        elif char in ')}]':
            if not stack or stack.pop() != matching[char]:
                return False

    return len(stack) == 0
