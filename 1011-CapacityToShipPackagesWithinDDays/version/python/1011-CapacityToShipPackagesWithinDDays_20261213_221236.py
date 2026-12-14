# Last updated: 13/12/2026, 22:12:36
1class Solution(object):
2    def shipWithinDays(self, weights, days):
3        """
4        :type weights: List[int]
5        :type days: int
6        :rtype: int
7        """
8        def can_ship(c):
9            curr_weight = 0
10            d=1
11            for w in weights:
12                if curr_weight+w <= c:
13                    curr_weight+=w
14                else:
15                    d+=1
16                    curr_weight=w    
17            if d > days:
18                return False
19            else:
20                return True
21
22        beg=max(weights)
23        end=sum(weights)
24        while beg<end:
25            mid=(beg+end)//2
26            if can_ship(mid) == False:
27                beg=mid+1
28            else:
29                end=mid
30        return end            