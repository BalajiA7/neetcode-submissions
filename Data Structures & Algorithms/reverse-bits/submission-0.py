class Solution:
    def reverseBits(self, n: int) -> int:
        res = ''
        val = 1

        for i in range(32):
            res += "1" if n & val else "0"
            val = val << 1
        
        return int(res, 2)
            


        