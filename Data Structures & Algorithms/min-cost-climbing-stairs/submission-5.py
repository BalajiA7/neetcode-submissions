class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [0] * n

        for idx in range(n-1, -1, -1):
            x = cost[idx] + (dp[idx+1] if idx+1 < n else 0) 
            y = cost[idx] + (dp[idx+2] if idx+2 < n else 0)
            dp[idx] = min(x,y)

        return min(dp[0], dp[1]) 