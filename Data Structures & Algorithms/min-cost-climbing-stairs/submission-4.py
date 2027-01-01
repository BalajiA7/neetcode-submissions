class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1] * n

        def f(idx):
            if idx >= n:
                return 0
            
            if dp[idx] != -1:
                return dp[idx]
            
            dp[idx] = min(cost[idx] + f(idx+1), cost[idx] + f(idx+2))
            return dp[idx]
        
        f(0)
        return min(dp[0], dp[1]) 