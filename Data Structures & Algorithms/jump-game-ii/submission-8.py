class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        count = 0 
        i = 0

        while i < n-1:
            if i+nums[i] >= n-1:
                count+=1
                break
            
            maxIdx = i
            maxReach = 0
            for j in range(1, nums[i]+1):
               candidate = i+j
               reach = candidate + nums[i+j]
               
               if reach > maxReach:
                maxReach = reach
                maxIdx = candidate
            
            i = maxIdx
            count+=1
                 
        return count
