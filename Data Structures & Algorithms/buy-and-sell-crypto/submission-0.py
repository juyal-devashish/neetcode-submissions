class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        cheapest = prices[0]
        maxprofit = 0

        for price in prices:
            if price < cheapest:
                cheapest = price
            profit = price - cheapest
            maxprofit = max(maxprofit, profit)
        
        return maxprofit
