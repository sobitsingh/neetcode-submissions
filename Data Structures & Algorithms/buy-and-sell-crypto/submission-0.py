class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        maxi = 0
        for i in range(1,len(prices)):
            sell = prices[i]

            if buy > sell:
                buy = sell
            else:
                profit = sell - buy
                if prices[i] < buy:
                    buy = prices[i]
                maxi = max(profit,maxi)
        return maxi



