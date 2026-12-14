class Solution:
    def getSum(self, a: int, b: int) -> int:
        carry = ans = 0
        bit = 1

        for i in range(32):
            x = 1 if a & bit else 0
            y = 1 if b & bit else 0

            sumBit = x ^ y ^ carry
            carry = (x & y) | (carry & (x ^ y))

            if sumBit:
                ans = ans | bit
            
            bit <<= 1
        
        if ans >= (1 << 31):
            ans = ans - (1 << 32)

        return ans