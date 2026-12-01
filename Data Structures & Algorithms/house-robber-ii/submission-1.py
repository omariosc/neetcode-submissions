from functools import cache

class Solution:
    def rob(self, nums: List[int]) -> int:
        
        @cache
        def helper(i: int) -> int:
            if i >= len(nums):
                return 0
            take = nums[i]
            if i + 2 < len(nums) - 1:
                take += helper(i + 2)
            skip = helper(i+1)

            return max(take, skip)
        
        return helper(0)