class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        totalSum = sum(nums)
        
        if totalSum - target < 0 or (totalSum - target) % 2:
            return 0

        target = (totalSum - target) // 2
        dp = [[-1] * (target+1) for _ in range(n+1)] 


        def findTarget(idx, currTarget):
            if currTarget < 0:
                return 0

            if idx < 0:
                return 1 if currTarget == 0 else 0
            
            if dp[idx][currTarget] != -1:
                return dp[idx][currTarget]

            pick = findTarget(idx-1, currTarget-nums[idx])
            notPick = findTarget(idx-1, currTarget)
            
            dp[idx][currTarget] = pick + notPick
            return pick + notPick
        
        return findTarget(n-1, target)
