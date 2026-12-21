class Solution:
    def isValid(self, s: str) -> bool:
        closing_map = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        stack = []
        for char in s:
            if char in closing_map:
                if stack and stack[-1] == closing_map[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return len(stack)==0