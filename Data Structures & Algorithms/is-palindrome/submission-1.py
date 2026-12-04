class Solution:
    def isPalindrome(self, s: str) -> bool:
        L="".join(c for c in s if c.isalnum())
        L2 = [c.lower() for c in L]
        n=len(L)
        for i in range(0,n):
            if L2[i]!=L2[n-i-1]:
                return False
        return True