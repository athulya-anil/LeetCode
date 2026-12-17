# Last updated: 17/12/2026, 11:24:14
class Solution:
    def checkString(self, s: str) -> bool:
        b_seen = False
        for char in s:
            if b_seen and char == "a":
                return False                  
            elif char == "b":
                b_seen = True
        return True          
        