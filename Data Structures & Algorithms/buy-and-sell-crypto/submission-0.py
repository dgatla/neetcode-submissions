class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        ans = 0
        for j in range(len(prices)):
            if prices[j] < prices[i]:
                i = j
                continue
            ans = max(ans, prices[j] - prices[i])
        return ans