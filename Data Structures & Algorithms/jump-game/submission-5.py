class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [False] * n
        dp[n-1] = True

        for idx in range(n-1,-1,-1):
            maxJump = nums[idx]

            for i in range(1, maxJump+1):
                if idx+i >= n-1:
                    dp[idx] = True
                elif dp[idx+i]:
                    dp[idx] = True
        
        return dp[0]

        # def dfs(idx):
        #     if memo[idx] != -1:
        #         return memo[idx]
                
        #     if idx >= n-1:
        #         return True
            
        #     maxJump = nums[idx]
        #     for i in range(1, maxJump+1):
        #         if dfs(idx+i):
        #             memo[idx] = True
        #             return True
            
        #     memo[idx] = False
        #     return False
        
        # return dfs(0)
        