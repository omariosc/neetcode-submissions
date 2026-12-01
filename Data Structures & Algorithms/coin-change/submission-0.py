from functools import cache

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        fewestCoins = float("inf")

        @cache
        def dfs(i, c, l):
            nonlocal fewestCoins
            
            if i == len(coins) or c < 0:
                return 0
            if c == 0:
                fewestCoins = min(fewestCoins, l)
            
            skip = dfs(i+1, c, l)
            take = 0
            if c - coins[i] >= 0:
                take = coins[i] + dfs(i, c - coins[i], l+1)
            return max(skip, take)
        
        dfs(0, amount, 0)

        return fewestCoins if fewestCoins != float("inf") else -1