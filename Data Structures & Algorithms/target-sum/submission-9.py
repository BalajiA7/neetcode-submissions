class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        totalSum = sum(nums)
        
        if totalSum - target < 0 or (totalSum - target) % 2:
            return 0

        target = (totalSum - target) // 2
        dp = [[0] * (target+1) for _ in range(n)]
        
        if nums[0] == 0:
            dp[0][0] = 2
        else:
            dp[0][0] = 1
            if nums[0] <= target:
                dp[0][nums[0]] = 1

        for idx in range(1, n):
            for currTarget in range(target+1):
                pick = 0

                if currTarget-nums[idx] >= 0:
                    pick = dp[idx-1][currTarget-nums[idx]]
                    
                notPick = dp[idx-1][currTarget]

                dp[idx][currTarget] = pick + notPick
        
        return dp[n-1][target]