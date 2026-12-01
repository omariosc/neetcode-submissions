class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        def dfs(i, cur):
            if i == len(nums):
                return cur
            
            skip = dfs(i + 1, cur)
            take = dfs(i + 1, cur ^ nums[i])
            return skip + take
        return dfs(0,0)