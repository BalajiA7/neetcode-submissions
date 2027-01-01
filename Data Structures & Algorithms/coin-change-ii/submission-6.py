class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        prev = [0] * (amount+1)
        
        for idx in range(n):
            curr = [0] * (amount+1)
            curr[0] = 1
            for amt in range(1, amount+1):
                pick = 0
                if coins[idx] <= amt:
                    pick = curr[amt-coins[idx]]
                notPick = prev[amt] if idx > 0 else 0

                curr[amt] = pick + notPick
            prev = curr
        
        return prev[amount]