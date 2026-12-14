class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0,1 
        maximum = 0
        while r < len(prices):
            prof = prices[r] - prices[l]
            if prof < 0:
                l = r
                r+=1
                pass
            maximum = max(maximum, prof)
            r+=1

        return maximum