# Last updated: 12/12/2026, 09:03:18
1class Solution(object):
2    def minEatingSpeed(self, piles, h):
3        """
4        :type piles: List[int]
5        :type h: int
6        :rtype: int
7        """
8        beg=1
9        end=max(piles)
10        while beg<end:
11            mid=(beg+end)//2
12            time_to_eat = 0
13            for p in piles:
14                time_to_eat += (p+mid-1)//mid
15            if time_to_eat > h:
16                beg=mid+1
17            else:
18                end=mid
19        return end                