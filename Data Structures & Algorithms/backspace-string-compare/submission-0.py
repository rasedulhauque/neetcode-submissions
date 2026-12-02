class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def convert(s: str):
            stack = []
            for char in s:
                if char == '#':
                    if stack:
                        stack.pop()
                else:
                    stack.append(char)
            print(stack)
            return "".join(stack)
        return convert(s) == convert(t)