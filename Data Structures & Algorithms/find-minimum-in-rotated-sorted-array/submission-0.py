class Solution:
    def findMin(self, nums: List[int]) -> int:
        n=len(nums)
        a=0
        b=n-1
        mid=(a+b)//2
        while a<b:
            mid=(a+b)//2
            if nums[mid]>=nums[b]:
                a=mid+1
            else :
                b=mid
        return nums[a]


        