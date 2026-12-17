# Last updated: 17/12/2026, 11:23:13
class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]

        for char in s:
            if stack and (ord(char) == ord(stack[-1])+1 or ord(char)+1 == ord(stack[-1]) or abs(ord(char) - ord(stack[-1]))==25):
                stack.pop()
            else:
                stack.append(char)          
        
        return ("".join(c for c in stack))