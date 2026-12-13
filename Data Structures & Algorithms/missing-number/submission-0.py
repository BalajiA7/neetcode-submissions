class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        hs = set(nums)

        for i in range(0, len(nums)+1):
            if i not in hs:
                return i
