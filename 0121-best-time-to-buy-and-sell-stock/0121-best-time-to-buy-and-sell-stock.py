class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        minprice=prices[0]
        profit=0
        for i in range(len(prices)):
            profit=max(profit,prices[i]-minprice)
            minprice=min(minprice,prices[i])
        return profit
        