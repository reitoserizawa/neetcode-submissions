class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        res = [float('inf')] * (len(cost)+2)
        res[-1] = 0
        res[-2] = 0

        for i in range(len(cost)-1, -1, -1):
            print(i)
            res[i] = min(res[i+1]+cost[i], res[i+2]+cost[i])
        
        return min(res[0], res[1])