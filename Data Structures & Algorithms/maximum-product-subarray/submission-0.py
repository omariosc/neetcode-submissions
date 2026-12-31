class Solution:
    def maxProduct(self,nums):
        cur_max=cur_min=res=nums[0]
        for i in range(1,len(nums)):
            x=nums[i]
            candidates=(x,x*cur_max,x*cur_min)
            cur_max=max(candidates)
            cur_min=min(candidates)
            res=max(res,cur_max)
        return res