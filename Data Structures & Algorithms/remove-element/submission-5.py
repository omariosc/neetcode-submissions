class Solution:
    def removeElement(self, nums, val):
        l,r=0,len(nums)-1
        while l<=r:
            if nums[l]==val:
                nums[l]=nums[r]
                r-=1
            else:
                l+=1
        return l