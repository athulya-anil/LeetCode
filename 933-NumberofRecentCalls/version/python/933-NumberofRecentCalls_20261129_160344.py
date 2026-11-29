# Last updated: 29/11/2026, 16:03:44
1from collections import deque
2class RecentCounter:
3
4    def __init__(self):
5        self.d=deque()
6
7    def ping(self, t: int) -> int:
8        self.d.append(t)
9        
10        while self.d[0]< t - 3000:
11            self.d.popleft()
12
13        return len(self.d)
14
15# Your RecentCounter object will be instantiated and called as such:
16# obj = RecentCounter()
17# param_1 = obj.ping(t)