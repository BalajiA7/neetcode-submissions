class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        total = sum(nums)
        # dp = [[-1] * (2*total+1)] * n
        dp = {}

        def totalWays(idx, total):
            if idx >= n:
                return 1 if total == target else 0
            
            if (idx, total) in dp:
                return dp[(idx, total)]
            
            # if dp[idx][total] != -1:
            #     return dp[idx][total]
            
            dp[(idx, total)] = totalWays(idx+1, total + nums[idx]) + totalWays(idx+1, total - nums[idx])
            return dp[(idx, total)]
        
        return totalWays(0, 0)
