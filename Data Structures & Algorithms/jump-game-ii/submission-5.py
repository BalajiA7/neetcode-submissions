class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * n

        for idx in range(n-2, -1, -1):
            minJump = n
            
            for i in range(1, nums[idx]+1):
                val = 0 if idx + i >= n-1 else dp[idx+i]
                minJump = min(minJump , 1 + val)
            
            dp[idx] = minJump
            
        return dp[0]