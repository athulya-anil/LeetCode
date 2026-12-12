# Last updated: 12/12/2026, 14:35:00
1class Solution(object):
2    def shipWithinDays(self, weights, days):
3        """
4        :type weights: List[int]
5        :type days: int
6        :rtype: int
7        """
8        def can_ship(c):
9            curr_cap=0
10            d=1
11            for w in weights:
12                if curr_cap + w <= c:
13                    curr_cap += w
14                else:
15                    d+=1
16                    curr_cap = w
17
18            if d > days:
19                return False
20
21            return True   
22
23        
24        beg=max(weights)
25        end=sum(weights)
26        while beg<end:
27            mid=(beg+end)//2
28            if can_ship(mid) == False:
29                beg=mid+1
30            else:
31                end=mid
32        return end            
33
34                  
35        