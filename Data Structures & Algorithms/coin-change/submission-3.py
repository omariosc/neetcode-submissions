from functools import cache

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        @cache
        def dfs(i, c):
            if c == 0:
                return 0
            if i == len(coins):
                return float("inf")
            if c < 0:
                return float("inf")
            
            skip = dfs(i+1, c)
            take = float("inf")
            if c - coins[i] >= 0:
                take = 1 + dfs(i, c - coins[i])
            return min(skip, take)
        
        coins = dfs(0, amount)

        return coins if coins != float("inf") else -1