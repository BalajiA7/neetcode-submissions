class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        x, y = 0, 0

        for i in range(0, len(nums)+1):
            x = x ^ i
        
        for i in range(len(nums)):
            y = y ^ nums[i]
           
        return x ^ y
