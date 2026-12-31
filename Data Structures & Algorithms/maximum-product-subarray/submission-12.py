class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        res = float("-inf")
        prefixProd, suffixProd = 1,1 

        for i in range(n):
            if prefixProd == 0:
                prefixProd = 1
            if suffixProd == 0:
                suffixProd = 1

            prefixProd *= nums[i]
            suffixProd *= nums[n-i-1]
            res = max(res, prefixProd, suffixProd)
        
        return res if res != float("-inf") else 0