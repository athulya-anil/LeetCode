# Last updated: 13/12/2026, 22:42:52
1class Solution(object):
2    def minimumSize(self, nums, maxOperations):
3        """
4        :type nums: List[int]
5        :type maxOperations: int
6        :rtype: int
7        """
8        def can_split(m):
9            op=0
10            for n in nums:
11                t = (n+m-1)//m
12                op+=t-1
13
14            if op>maxOperations:
15                return False
16            else:
17                return True        
18
19        beg=1
20        end=max(nums)
21        while beg<end:
22            mid=(beg+end)//2
23            if can_split(mid) == False:
24                beg=mid+1
25            else:
26                end=mid
27        return end            
28