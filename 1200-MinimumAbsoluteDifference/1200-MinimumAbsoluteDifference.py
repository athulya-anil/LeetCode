# Last updated: 17/12/2026, 11:27:50
class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        arr.sort()
        diff=float('inf')
        l=[]
        for i in range(1,len(arr)):
            curr_diff=arr[i]-arr[i-1]
            diff=min(curr_diff,diff)

        for i in range(1,len(arr)):
            curr_diff=arr[i]-arr[i-1]  
            if curr_diff == diff:
                l.append([arr[i-1],arr[i]])
        return l