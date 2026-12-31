class Solution:
    def largestRectangleArea(self,heights):
        stack=[]
        maxArea=0
        for i,h in enumerate(heights):
            newStart=i
            while stack and h<stack[-1][1]:
                index,height=stack.pop()
                maxArea=max(maxArea,height*(i-index))
                newStart=index
            stack.append((newStart,h))
        for index,height in stack:
            maxArea=max(maxArea,height*(len(heights)-index))
        return maxArea