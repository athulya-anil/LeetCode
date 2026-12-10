# Last updated: 09/12/2026, 22:16:03
1class Solution:
2    def isValid(self, s: str) -> bool:
3        dict1={"]":"[","}":"{",")":"("}
4        stack=[]
5
6        for char in s:
7            if char not in dict1:
8                stack.append(char)
9            elif stack:
10                if stack.pop() != dict1[char]:
11                    return False
12            else:
13                return False
14                               
15        return not stack             
16
17        
18        