class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        for i in range(0, 31):
            pos = (1 << i) & n
            if pos:
                count +=1
        
        return count
        