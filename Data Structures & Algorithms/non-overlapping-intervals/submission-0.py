class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[0])

        result = 0
        prev_end = intervals[0][1]

        for start, end in intervals[1:]:
            if start >= prev_end:  # non overlap interval
                prev_end = start
            else:
                prev_end = min(prev_end, end)  # if overlap, remove the one ends later
                result += 1
        
        return result