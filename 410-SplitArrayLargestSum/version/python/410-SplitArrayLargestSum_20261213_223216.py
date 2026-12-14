# Last updated: 13/12/2026, 22:32:16
1class Solution(object):
2    def splitArray(self, nums, k):
3        """
4        :type nums: List[int]
5        :type k: int
6        :rtype: int
7        """
8        def can_split(mid):
9            running_sum=0
10            split=1
11            for n in nums:
12                if running_sum + n <= mid:
13                    running_sum+=n
14                else:
15                    split+=1
16                    running_sum=n
17            if split > k:
18                return False
19            else:
20                return True  
21
22        beg=max(nums)
23        end=sum(nums)
24        while beg<end:
25            mid=(beg+end)//2
26            if can_split(mid) == False:
27                beg=mid+1
28            else:
29                end=mid    
30        return end
31
32
33
34
35
36        