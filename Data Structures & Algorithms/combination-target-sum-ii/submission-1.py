class Solution:
    def combinationSum2(self,candidates,target):
        candidates.sort()
        res=[]
        combination=[]
        def dfs(start,remaining):
            if remaining==0:
                res.append(combination.copy())
                return
            for i in range(start,len(candidates)):
                if i>start and candidates[i]==candidates[i-1]:
                    continue
                if candidates[i]>remaining:
                    break
                combination.append(candidates[i])
                dfs(i+1,remaining-candidates[i])
                combination.pop()
        dfs(0,target)
        return res