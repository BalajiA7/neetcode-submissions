class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = []
        def countOne(n):
            res = 0
            while n:
                res+=1
                n &= (n-1)
            
            return res
        

        for num in range(n+1):
            ans.append(countOne(num))
        
        return ans

        