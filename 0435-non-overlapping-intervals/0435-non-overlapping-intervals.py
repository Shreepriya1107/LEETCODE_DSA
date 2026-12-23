class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        p = intervals[0][1]
        count=0
        for s,e in intervals[1:]:
            if s<p:
                count+=1
                p = min(p,e)
            else:
                p = e

        return count


            
        