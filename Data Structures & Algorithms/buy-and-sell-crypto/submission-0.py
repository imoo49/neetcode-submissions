class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        m=0
        for j in range(0,n):
            i=j+1
            while i<=n-1 :
                s=prices[i]-prices[j]
                m=max(m,s)
                i+=1
        return m
                