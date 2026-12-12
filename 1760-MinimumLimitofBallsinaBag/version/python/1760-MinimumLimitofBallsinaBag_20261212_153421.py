# Last updated: 12/12/2026, 15:34:21
1class Solution(object):
2    def minimumSize(self, nums, maxOperations):
3        """
4        :type nums: List[int]
5        :type maxOperations: int
6        :rtype: int
7        """
8        def splits(m):
9            op=0
10            for n in nums:
11                bag = (n+m-1)//m
12                op+=bag-1
13
14            if op > maxOperations:
15                return False
16
17            return True    
18        beg=1
19        end=max(nums)
20        while beg<end:
21            mid=(beg+end)//2
22            if splits(mid) == False:
23                beg=mid+1
24            else:
25                end=mid
26        return end            
27
28