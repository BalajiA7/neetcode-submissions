class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        totalSum = sum(nums)
        
        if totalSum - target < 0 or (totalSum - target) % 2:
            return 0

        target = (totalSum - target) // 2
        prev = [0] * (target+1)
        
        if nums[0] == 0:
            prev[0] = 2
        else:
            prev[0] = 1
            if nums[0] <= target:
                prev[nums[0]] = 1

        for idx in range(1, n):
            curr = [0] * (target+1)
            for currTarget in range(target+1):
                pick = 0

                if currTarget-nums[idx] >= 0:
                    pick = prev[currTarget-nums[idx]]
                    
                notPick = prev[currTarget]

                curr[currTarget] = pick + notPick
            prev = curr
        
        return prev[target]