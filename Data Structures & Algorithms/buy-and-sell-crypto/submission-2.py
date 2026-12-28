class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy=prices[0]
        maxProfit=0
        for i in range(len(prices)):
            if buy>prices[i]:
                buy=prices[i]
            else:
                profit=prices[i]-buy
                maxProfit=max(profit,maxProfit)

        return maxProfit