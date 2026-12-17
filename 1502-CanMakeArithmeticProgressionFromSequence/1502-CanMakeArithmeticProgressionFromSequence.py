# Last updated: 17/12/2026, 11:26:40
class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        arr.sort()
        if len(arr)<=2:
            return True
        diffs=arr[1]-arr[0]
        for i in range(2,len(arr)):
            if arr[i]-arr[i-1] != diffs:
                return False
        return True
        