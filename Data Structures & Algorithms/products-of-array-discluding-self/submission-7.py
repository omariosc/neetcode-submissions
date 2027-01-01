class Solution:
    def productExceptSelf(self,nums):
        n=len(nums)
        res=[1]*n
        prefix=suffix=1
        for i in range(n):
            res[i]*=prefix
            prefix*=nums[i]
            j=n-1-i
            res[j]*=suffix
            suffix*=nums[j]
        return res