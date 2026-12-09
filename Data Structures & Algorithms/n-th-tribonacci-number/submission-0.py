class Solution:
    def tribonacci(self, n: int) -> int:
        if n < 2:
            return n

        prev2, prev1, cur = 0, 1, 1
        for _ in range(3, n+1):
            prev2, prev1, cur = prev1, cur, prev2+prev1+cur
        
        return cur