class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        numMap = {
            str(i) for i in range(1,27)
        }
        dp = [0] * (n+1)
        dp[n] = 1

        for idx in range(n-1, -1, -1):
            ans = 0
            for i in range(idx, n):
                numStr = s[idx:i+1]
                if numStr in numMap:
                    ans+= dp[i+1]
            
            dp[idx] = ans
        
        return dp[0]
                

