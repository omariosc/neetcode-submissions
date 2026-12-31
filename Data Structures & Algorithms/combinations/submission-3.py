class Solution:
    def combine(self,n,k):
        res=[]
        combination=[]
        def dfs(start):
            if len(combination)==k:
                res.append(combination.copy())
                return
            remaining=k-len(combination)
            for num in range(start,n-remaining+2):
                combination.append(num)
                dfs(num+1)
                combination.pop()
        dfs(1)
        return res