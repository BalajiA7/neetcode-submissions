class Solution:
    def myPow(self, x: float, n: int) -> float:
        N = abs(n)

        def calcPow(x, n):
            if n == 0:
                return 1
            
            half = calcPow(x, n//2)
            res = half * half

            if n%2 ==1:
                res = res * x

            return res
        
        res = calcPow(x,N)
        return 1/res if n < 0 else res