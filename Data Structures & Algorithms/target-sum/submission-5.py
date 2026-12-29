class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        offset = sum(nums)
        dp = [[-1] * (2*offset+1) for _ in range(n)]

        def totalWays(idx, total):
            if idx >= n:
                return 1 if total == target else 0
            
            if dp[idx][total+offset] != -1:
                return dp[idx][total+offset]
            
            dp[idx][total+offset] = totalWays(idx+1, total + nums[idx]) + totalWays(idx+1, total - nums[idx])
            return dp[idx][total+offset]
        
        return totalWays(0, 0)
