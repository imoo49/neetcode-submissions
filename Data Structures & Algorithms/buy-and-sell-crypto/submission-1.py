class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        l=0 #jour d'achat
        r=1 #jour de vente
        m=0
        while r<n:
            s=prices[r]-prices[l]
            if prices[r]<prices[l]:
                l=r
            else:
                m=max(m,s)
            r+=1    
        return m
                