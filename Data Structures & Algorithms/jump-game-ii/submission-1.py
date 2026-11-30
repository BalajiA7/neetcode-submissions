class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        memo = [-1] * n

        def dfs(idx):
            if idx >= n-1:
                return 0
            
            if memo[idx] != -1:
                return memo[idx]
    
            maxJump = nums[idx]
            minJump = n
            for i in range(1, maxJump+1):
                minJump = min(minJump , 1 + dfs(idx+i))
            
            memo[idx] = minJump
            return minJump
        
        return dfs(0)
        