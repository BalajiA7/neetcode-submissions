class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        res = 0
        ans = []

        for i in range(n):
            digit = digits[i]
            res = res * 10 + digit

        res+=1
        while res:
            lastDigit = res % 10
            ans.append(lastDigit)
            res = res // 10

        ans.reverse() 
        return ans
