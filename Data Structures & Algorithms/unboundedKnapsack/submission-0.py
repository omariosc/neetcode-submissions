from functools import cache

class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        
        @cache
        def dfs(i: int, total: int) -> int:
            if i == len(profit):
                return total

            skip = dfs(i + 1, total)
            
            take = 0
            if total - weight[i] >= 0:
                take = profit[i] + dfs(i, total - weight[i])

            return max(skip, take)

        return dfs(0, capacity)