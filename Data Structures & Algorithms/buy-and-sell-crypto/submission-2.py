class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        leftMin = prices[0]
        for num in prices:
            currentProfit = num - leftMin
            if currentProfit > profit:
                profit = currentProfit
            if num < leftMin:
                leftMin = num
        return profit
            
        