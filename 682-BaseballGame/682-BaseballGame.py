# Last updated: 17/12/2026, 11:30:38
class Solution:
    def calPoints(self, operations: list[str]) -> int:
        score=[]
        for char in operations:
            if char == "C" and score:
                score.pop()
            elif char == "D": 
                score.append(score[-1]*2)
            elif char == "+" and score:
                score.append(score[-1]+score[-2])
            else:
                score.append(int(char))   

        if score:
            return sum(score) 
        else:
            return 0          
        