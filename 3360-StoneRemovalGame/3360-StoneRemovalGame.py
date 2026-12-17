# Last updated: 17/12/2026, 11:23:29
class Solution:
    def canAliceWin(self, n: int) -> bool:
        count = 10
        alice = True
        while n>=count:
            n -= count
            count-=1
            alice = not alice
        return not alice        



        