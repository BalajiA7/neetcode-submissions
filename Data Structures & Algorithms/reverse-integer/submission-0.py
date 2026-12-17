class Solution:
    def reverse(self, x: int) -> int:
        num = abs(x)
        MAX_INT = 2**31 - 1
        val = 0


        while num:
            lastDigit = num % 10
            if val * 10 > MAX_INT:
                return 0
            val =  val * 10 + lastDigit
            num = num // 10
        
        return val if x >= 0 else -val
