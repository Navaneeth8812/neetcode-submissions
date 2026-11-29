class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buying_price = []
        profit =0
        for i in range(len(prices)):
            buying_price = prices[i]
            for j in range(i+1, len(prices)):
                selling_price = prices[j]
                profit = max(profit,selling_price-buying_price)
        return profit
        
