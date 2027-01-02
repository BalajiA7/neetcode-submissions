class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        numMap = {
            str(i) for i in range(1,27)
        }
        dp = [-1] * n

        def ways(idx):
            if idx >= n:
                return 1
            
            if dp[idx] != -1:
                return dp[idx]
            
            ans = 0
            for i in range(idx, n):
                numStr = s[idx:i+1]
                if numStr in numMap:
                    ans+= ways(i+1)
            
            dp[idx] = ans
            return ans
        
        return ways(0)
                




        