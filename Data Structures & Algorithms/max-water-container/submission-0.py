class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        m=min(heights[0],heights[n-1])*(n-1)
        i=0
        j=n-1
        while i<j:
            res=min(heights[i],heights[j])*(j-i)
            if heights[i]<=heights[j]:
                m=max(res,m)
                i+=1
            elif heights[i]>heights[j]:
                m=max(res,m)
                j-=1
        return m