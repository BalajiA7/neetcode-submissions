class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n not in seen:
            seen.add(n)
            n = self.sumOfSquares(n)
            
            if n == 1:
                return True
        
        return False

    def sumOfSquares(self,n:int)-> int:
        res = 0
        while n:
            lastdigit = n % 10
            n = n // 10
            res += lastdigit ** 2
        return res
