# Last updated: 17/12/2026, 11:26:21
class Solution:
    def makeGood(self, s: str) -> str:
        seen=[]
        for char in s:
            if seen and seen[-1] != char and char.lower() == seen[-1].lower():  
                seen.pop()
            else:
                seen.append(char)    

        return ''.join(c for c in seen)      

        