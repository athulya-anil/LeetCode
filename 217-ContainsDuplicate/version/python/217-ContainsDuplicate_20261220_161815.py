# Last updated: 20/12/2026, 16:18:15
1class Solution(object):
2    def containsDuplicate(self, nums):
3        """
4        :type nums: List[int]
5        :rtype: bool
6        """
7        seen=set()
8        for n in nums:
9            if n not in seen:
10                seen.add(n)
11            else:
12                return True
13        return False            
14        