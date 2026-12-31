class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        res = float("-inf")
        prefixProd, suffixProd = 1,1 

        for i in range(n):
            if nums[i] != 0:
                prefixProd *= nums[i]
                res = max(res, prefixProd)
            else:
                res = max(res, nums[i])
                prefixProd = 1
        
        for i in range(n-1, -1, -1):
            if nums[i] != 0:
                suffixProd *= nums[i]
                res = max(res, suffixProd)
            else:
                res = max(res, nums[i])
                suffixProd = 1
        
        return res if res != float("-inf") else 0