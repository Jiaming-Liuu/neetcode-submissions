"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True
        
        intervals.sort(key=lambda x: x.start)

        merge_block = intervals[0]

        for interval in intervals[1:]:
            if interval.start >= merge_block.end:
                merge_block.end = interval.end
            else:
                return False
        
        return True