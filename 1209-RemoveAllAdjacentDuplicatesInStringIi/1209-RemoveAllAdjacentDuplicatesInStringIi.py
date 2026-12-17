# Last updated: 17/12/2026, 11:27:37
class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack=[]#[char,count]
        for char in s:
            if stack and stack[-1][0] == char:
                stack[-1][1] += 1
            else:
                stack.append([char,1])    
            
            if stack and stack[-1][1] == k:
                stack.pop()   

        return("".join((char*count) for char, count in stack) )   

