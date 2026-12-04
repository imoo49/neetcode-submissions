class Solution:
    def isPalindrome(self, s: str) -> bool:
        L="".join(c.lower() for c in s if c.isalnum())
        n=len(L)
        for i in range(0, n//2):
            if L[i]!=L[n-i-1]:
                return False
        return True