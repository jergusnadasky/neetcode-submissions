class Solution:
    def climbStairs(self, n: int) -> int:
        
        if n == 1:
            return 1

        if n == 2:
            return 2

        prevPrev = 1
        prev = 2

        for i in range(n-2):
            nextnum = prevPrev + prev
            prevPrev = prev
            prev = nextnum
            
        return nextnum
        
