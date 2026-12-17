# Last updated: 17/12/2026, 11:25:47
from collections import deque
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q=deque(students)
        stack=sandwiches[::-1]
        count = 0
        while q and stack and count<len(q):
            if q[0] == stack[-1]:
                stack.pop()
                q.popleft()
                count = 0
            else:
                q.append(q.popleft())
                count+=1
                    
        return len(q)
        