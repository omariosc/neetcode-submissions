class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        memo = {}
        def dfs(i: int, t: int) -> int:
            if t == 0 and i == len(nums):
                return 1
            if i == len(nums):
                return 0

            subtract = dfs(i+1, t - nums[i])
            add = dfs(i+1, t + nums[i])
            memo[(i,t)] = max(subtract, add)
            return memo[(i,t)]
        
        return dfs(0, target)
            
            