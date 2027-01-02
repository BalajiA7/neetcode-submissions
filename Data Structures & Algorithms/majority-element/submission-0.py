class Solution:
    def majorityElement(self, nums):
        n = len(nums)
        nums.sort()

        curr, count = nums[0], 1

        for i in range(1, n):
            if nums[i] == curr:
                count+=1
            else:
                count = 1
                curr = nums[i]
            
            if count > n//2:
                return curr

        return curr