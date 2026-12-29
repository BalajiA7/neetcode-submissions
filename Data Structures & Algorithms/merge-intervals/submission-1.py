class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
                
        i = 1
        while i < len(intervals):
            x1,x2 = intervals[i-1][0], intervals[i-1][1]
            y1,y2 = intervals[i][0], intervals[i][1]

            if y1<=x2:
                newInterval = [min(x1,y1), max(x2,y2)]
                intervals[i-1: i+1] = [newInterval]
            else:
                i+=1
        
        return intervals
            




