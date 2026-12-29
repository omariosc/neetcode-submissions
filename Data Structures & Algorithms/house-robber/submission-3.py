class Solution:
    def rob(self,nums):
        a=b=0
        for money in nums:
            a,b=max(a,b+money),a
        return a