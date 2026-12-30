# Iterating with current i as buy value
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        l = len(prices)
        sell = l-1

        for buy in range(l-1, -1, -1):
            profit = max(profit, prices[sell]-prices[buy])
            if prices[buy] > prices[sell]:
                sell = buy
        
        return profit
        