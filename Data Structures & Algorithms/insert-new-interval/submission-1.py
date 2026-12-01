class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if len(intervals) == 0:
            return [newInterval]

        def conflict(a, b):
            startA, endA = a
            startB, endB = b
            return False if endB < startA else True

        def merge(res):
            top = res.pop()
            second = res.pop()
            res.append([min(top[0], second[0]), max(top[1], second[1])])
                
        res = []
        newStart, newEnd = newInterval
        for i, (start, end) in enumerate(intervals):
            res.append([start, end])
            if start <= newStart and (i == len(intervals) - 1 or (i < len(intervals) - 1 and newStart <= intervals[i+1][0])):
                res.append(newInterval)
            while len(res) > 1 and conflict(res[-1], res[-2]):
                merge(res)
        return res
