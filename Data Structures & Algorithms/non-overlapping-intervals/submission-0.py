class Solution:
    def eraseOverlapIntervals(self,intervals):
        intervals.sort()
        end=intervals[0][1]
        removed=0
        for start,curr_end in intervals[1:]:
            if start<end:
                removed+=1
                end=min(end,curr_end)
            else:
                end=curr_end
        return removed