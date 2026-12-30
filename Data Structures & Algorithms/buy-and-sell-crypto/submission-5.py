# Iterating with current i as buy value
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # l -> buy index, r -> sell index
        length = len(prices)
        r = length - 1
        l = length - 1
        profit = 0

        while l>=0:
            new_profit = prices[r] - prices[l]
            profit = max(new_profit, profit)
            if prices[l] > prices[r]:
                r = l
            l -= 1


        return profit
        