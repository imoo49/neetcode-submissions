class Solution:
    def search(self, nums: List[int], target: int) -> int:
        a=0
        b=len(nums)-1
        while a<=b:
            mid=(a+b)//2
            if nums[mid]==target:
                return mid
            elif nums[a]<=nums[mid]:
                if target<nums[mid] and target>=nums[a] :
                    b=mid-1
                else:
                    a=mid+1
            else:
                if target>nums[mid] and target<=nums[b]:
                    a=mid+1
                else:
                    b=mid-1
            
        return -1

        
        
        