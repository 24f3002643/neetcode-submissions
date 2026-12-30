# Iterating with current i as sell value
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        buy = 0
        l = len(prices)

        for sell in range(l):
            profit = max(profit, prices[sell]-prices[buy])
            if prices[sell] < prices[buy]:
                buy = sell
        
        return max(profit, 0)