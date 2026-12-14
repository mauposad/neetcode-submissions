class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0,1 
        maximum = 0
        while r < len(prices):
            prof = prices[r] - prices[l]
            print(f"profit: {prof}\n")
            if prof < 0:
                l = r
                r+=1
                print(f"passing through")
                pass
            maximum = max(maximum, prof)
            print(f"max {maximum}")
            r+=1

        return maximum