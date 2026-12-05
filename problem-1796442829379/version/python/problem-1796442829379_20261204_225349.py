# Last updated: 04/12/2026, 22:53:49
1class Solution:
2    def resultingString(self, s: str) -> str:
3        stack=[]
4
5        for char in s:
6            if stack and (ord(char) == ord(stack[-1])+1 or ord(char)+1 == ord(stack[-1]) or abs(ord(char) - ord(stack[-1]))==25):
7                stack.pop()
8            else:
9                stack.append(char)          
10        
11        return ("".join(c for c in stack))