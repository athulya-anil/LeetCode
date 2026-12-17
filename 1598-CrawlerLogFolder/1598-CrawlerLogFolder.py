# Last updated: 17/12/2026, 11:26:03
class Solution:
    def minOperations(self, logs: list[str]) -> int:
        stack=[]
        ops=0
        for op in logs:
            if op == "../":
                if stack:
                    stack.pop()
                else:
                    continue
            elif op == "./":
                continue
            else:
                stack.append(op)    
        while stack:
            ops+=1
            stack.pop()        
        return ops        




        