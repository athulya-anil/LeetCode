# Last updated: 13/12/2026, 22:02:52
1class Solution(object):
2    def minEatingSpeed(self, piles, h):
3        """
4        :type piles: List[int]
5        :type h: int
6        :rtype: int
7        """
8        def can_eat(k):
9            t=0
10            for p in piles:
11                t+= (p+k-1)//k
12
13            if t > h:
14                return False
15            return True
16
17        beg=1
18        end=max(piles)
19        while beg<end:
20            mid=(beg+end)//2
21            if can_eat(mid) == False:
22                beg=mid+1
23            else:
24                end=mid
25        return end                         