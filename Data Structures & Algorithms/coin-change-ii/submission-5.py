class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        dp = [[0] * (amount+1) for _ in range(n)]

        for i in range(n):
            dp[i][0] = 1
        
        for idx in range(n):
            for amt in range(1, amount+1):
                pick = 0
                if coins[idx] <= amt:
                    pick = dp[idx][amt-coins[idx]]
                
                notPick = dp[idx-1][amt] if idx > 0 else 0
                
                dp[idx][amt] = pick + notPick
        
        return dp[n-1][amount]