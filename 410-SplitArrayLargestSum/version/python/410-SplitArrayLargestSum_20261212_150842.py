# Last updated: 12/12/2026, 15:08:42
1class Solution(object):
2    def splitArray(self, nums, k):
3        """
4        :type nums: List[int]
5        :type k: int
6        :rtype: int
7        """
8        def check(mid):
9            running_sum=0
10            split = 1
11            for n in nums:
12                if running_sum + n <= mid:
13                    running_sum += n
14                else:
15                    running_sum = n
16                    split += 1  
17            if split > k:
18                return False
19            return True              
20
21        beg=max(nums)
22        end=sum(nums)
23
24        while beg<end:
25            mid=(beg+end)//2
26            if check(mid) == False:
27                beg=mid+1
28            else:
29                end=mid    
30        return end