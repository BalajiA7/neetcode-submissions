class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        dp ={}

        def f(idx, amount):
            if idx < 0:
                return 1 if amount == 0 else 0
            
            if (idx,amount) in dp:
                return dp[(idx, amount)]
            
            pick = 0
            if coins[idx] <= amount:
                pick = f(idx, amount-coins[idx])
            
            notPick = f(idx-1, amount)
            
            dp[(idx,amount)] = pick + notPick
            return pick + notPick
        
        return f(n-1, amount)