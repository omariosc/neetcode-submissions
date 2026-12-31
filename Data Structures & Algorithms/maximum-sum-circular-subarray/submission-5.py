class Solution:
    def maxSubarraySumCircular(self,nums):
        total=0
        cur_max=cur_min=0
        max_sum=min_sum=nums[0]
        for num in nums:
            cur_max=max(num,cur_max+num)
            cur_min=min(num,cur_min+num)
            max_sum=max(max_sum,cur_max)
            min_sum=min(min_sum,cur_min)
            total+=num
        if max_sum<0:
            return max_sum
        return max(max_sum,total-min_sum)