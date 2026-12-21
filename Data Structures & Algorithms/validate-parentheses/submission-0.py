class Solution:
    def isValid(self, s: str) -> bool:
        closing_map = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        stack = []
        for char in s:
            if len(stack) != 0 and char in closing_map:
                opening_brac = stack.pop()

                if closing_map[char] != opening_brac:
                    return False
            else:
                stack.append(char)
        return len(stack) == 0
        