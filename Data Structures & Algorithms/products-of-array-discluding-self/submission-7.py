class Solution:
    def gauche(self,nums):
        n = len(nums)
        G = [1] * n
        for i in range(1, n):
            G[i] = G[i-1] * nums[i-1]
        return G
    def droite(self,nums):
        n = len(nums)
        D=[1]*n
        for i in range(n-2,-1,-1):
            D[i] = D[i+1] * nums[i+1]
        return D
        
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result=[]
        G=self.gauche(nums)
        D=self.droite(nums)
        for i in range(n):
            result.append(G[i] * D[i])
        return result
        
        









        