# Last updated: 17/12/2026, 11:30:42
class Solution:
    def judgeCircle(self, moves: str) -> bool:
        x=0
        y=0
        for char in moves:
            if char == "U":
                x+=1
            if char == "D":
                x-=1 
            if char == "L":
                y-=1   
            if char == "R":
                y+=1       
        return True if y == 0 and x == 0 else False           
