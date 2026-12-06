class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        debut=0
        m=0
        vus=set()
        for fin in range(0,n):
            while s[fin] in vus:
                vus.remove(s[debut])
                debut+=1
            c=fin-debut+1
            vus.add(s[fin])
            m=max(m,c)
        return m
        