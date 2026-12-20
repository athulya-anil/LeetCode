# Last updated: 20/12/2026, 16:41:03
1from collections import Counter
2class Solution(object):
3    def containsDuplicate(self, nums):
4        """
5        :type nums: List[int]
6        :rtype: bool
7        """
8        set1=set(nums)
9        if len(set1) < len(nums):
10            return True
11        return False    