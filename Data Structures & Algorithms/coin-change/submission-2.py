from functools import cache
import sys

sys.setrecursionlimit(20000)

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        @cache
        def dfs(i, c):
            if c == 0:
                return 0
            if i == len(coins):

                return float("inf")
            
            take = float("inf")
            take = skip
            if c - coins[i] >= 0:
                take = 1 + dfs(i, c - coins[i])
            return min(skip, take)
        
        coins = dfs(0, amount)

        return coins if coins != float("inf") else -1