class Solution:
    def rob(self,nums):
        if len(nums)==1:
            return nums[0]
        def helper(start,end):
            a=b=0
            for i in range(start,end):
                a,b=max(a,b+nums[i]),a
            return a
        return max(helper(0,len(nums)-1),helper(1,len(nums)))