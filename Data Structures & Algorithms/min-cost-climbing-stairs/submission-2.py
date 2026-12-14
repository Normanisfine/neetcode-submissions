class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        minCost = [float('inf')]*(len(cost) + 1)
        if len(cost) <= 2:
            return min(cost)
        minCost[0] = 0
        minCost[1] = 0
        for i in range(2, len(cost)+1):
            minCost[i] = min(cost[i-1] + minCost[i-1], cost[i-2] + minCost[i-2])
        return minCost[-1]