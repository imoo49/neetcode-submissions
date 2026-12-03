class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        L =sorted(set(nums))
        n=len(L)
        res=1
        m=1
        if nums==[]:
            return 0
        
        for i in range(1,n):
            if L[i]==L[i-1]+1:
                res+=1
                m=max(m,res)
            else:
                res=1    
        return m