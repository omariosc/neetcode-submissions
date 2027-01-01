class Solution:
    def jump(self,nums):
        l=r=jumps=0
        while r<len(nums)-1:
            furthest=r
            for i in range(l,r+1):
                furthest=max(furthest,i+nums[i])
            l=r+1
            r=furthest
            jumps+=1
        return jumps