class Solution:
    def maxSubArray(self,nums):
        cur=0
        total=float('-inf')
        for n in nums:
            cur+=n
            total=max(cur,total)
            if cur<0:
                cur=0
        return total