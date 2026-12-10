# Last updated: 09/12/2026, 22:42:41
1class RecentCounter:
2    def __init__(self):
3        self.request=deque()
4        
5    def ping(self, t: int) -> int:
6        self.request.append(t)
7
8        while self.request[0]< t-3000:
9            self.request.popleft()
10
11        return (len(self.request))    
12
13
14# Your RecentCounter object will be instantiated and called as such:
15# obj = RecentCounter()
16# param_1 = obj.ping(t)