class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left_min = prices[0]
        profit = 0
        for price in prices:
            if price < left_min:
                left_min = price
            delta = price - left_min
            if delta > profit:
                profit = delta
        return profit if profit else 0
        