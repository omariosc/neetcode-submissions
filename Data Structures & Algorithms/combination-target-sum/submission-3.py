class Solution:
    def combinationSum(self,candidates,target):
        res=[]
        combination=[]
        def dfs(start,remaining):
            if remaining==0:
                res.append(combination.copy())
                return
            for i in range(start,len(candidates)):
                num=candidates[i]
                if num<=remaining:
                    combination.append(num)
                    dfs(i,remaining-num)
                    combination.pop()
        dfs(0,target)
        return res