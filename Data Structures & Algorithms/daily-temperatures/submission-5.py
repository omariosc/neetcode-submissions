class Solution:
    def dailyTemperatures(self,temperatures):
        res=[0]*len(temperatures)
        stack=[]
        for i,temp in enumerate(temperatures):
            while stack and temp>temperatures[stack[-1]]:
                j=stack.pop()
                res[j]=i-j
            stack.append(i)
        return res