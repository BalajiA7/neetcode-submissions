class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        numMap = {
            str(i) for i in range(1,27)
        }
        next1, next2 = 1, 0

        for idx in range(n-1, -1, -1):
            curr = 0
            for i in range(idx, min(idx + 2, n)):
                numStr = s[idx:i+1]
                if numStr in numMap:
                    if i == idx:
                        curr += next1
                    else:
                        curr += next2
                    # ans+= dp[i+1]
            
            next2 = next1
            next1 = curr 
        
        return next1
                