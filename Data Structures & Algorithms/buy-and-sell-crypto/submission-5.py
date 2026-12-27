class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        maxProfit = 0
        for p in prices:
            if p < buy:
                buy = p
            if p - buy > maxProfit:
                maxProfit = p - buy
        return maxProfit