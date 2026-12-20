# Last updated: 20/12/2026, 16:37:55
1from collections import Counter
2class Solution(object):
3    def containsDuplicate(self, nums):
4        """
5        :type nums: List[int]
6        :rtype: bool
7        """
8        nums=Counter(nums) #using na dictionary to store the numbers as the key and their occurence as it's value 
9
10        for value in nums.values():
11            if value > 1: #if a number is found more than once
12                return True
13        return False
14