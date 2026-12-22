class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        cost+=[0]
        for i in range(2,n+1):
            cost[i]+=min(cost[i-1],cost[i-2])
        return cost[-1]

        