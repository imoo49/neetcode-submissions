class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        L=[]
        n=len(nums)
        nums.sort()
        for i in range(n):
            l=i+1
            r=n-1
            if nums[i]>0:
                break
            if i > 0 and nums[i] == nums[i-1]:
                continue
            while l<r:
                s=nums[i]+nums[l]+nums[r]
                if s<0:
                    l+=1
                elif s>0:
                    r-=1
                else:
                    L.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l<r and nums[l]==nums[l-1]:
                        l+=1
            
        return L

        