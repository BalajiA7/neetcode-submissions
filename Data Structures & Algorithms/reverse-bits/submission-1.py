class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        x = 1
        y = 1 << 31

        for i in range(32):
            res += y if (n & x) else 0
           
            x = x << 1
            y = y >> 1
        
        return res