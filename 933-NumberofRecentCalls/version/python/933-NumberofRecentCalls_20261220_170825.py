# Last updated: 20/12/2026, 17:08:25
1class RecentCounter(object):
2
3    def __init__(self):
4        self.q=deque()
5
6    def ping(self, t):
7        """
8        :type t: int
9        :rtype: int
10        """
11        self.q.append(t)
12
13        while self.q[0] < t - 3000:
14            self.q.popleft()
15            
16        return len(self.q)   
17
18
19# Your RecentCounter object will be instantiated and called as such:
20# obj = RecentCounter()
21# param_1 = obj.ping(t)