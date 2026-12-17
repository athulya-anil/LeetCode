# Last updated: 17/12/2026, 11:23:57
class Solution:
    def removeStars(self, s: str) -> str:
        stack=[]
        for char in s:
            if char != "*":
                stack.append(char)
            elif stack and char == "*":
                stack.pop()
        return ''.join(c for c in stack)            

        