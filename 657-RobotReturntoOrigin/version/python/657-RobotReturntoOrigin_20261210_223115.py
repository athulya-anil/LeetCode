# Last updated: 10/12/2026, 22:31:15
1class Solution:
2    def judgeCircle(self, moves: str) -> bool:
3        x=0
4        y=0
5        for char in moves:
6            if char == "U":
7                x+=1
8            if char == "D":
9                x-=1 
10            if char == "L":
11                y-=1   
12            if char == "R":
13                y+=1       
14        return True if y == 0 and x == 0 else False           
15