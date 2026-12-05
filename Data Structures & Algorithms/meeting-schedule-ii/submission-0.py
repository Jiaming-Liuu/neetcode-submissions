"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

from collections import defaultdict

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:        
        timeline = defaultdict(int)

        for interval in intervals:
            timeline[interval.start] += 1
            timeline[interval.end] -= 1
        
        cur = maxx = 0
        for i in sorted(timeline.keys()):
            cur += timeline[i]
            maxx = max(maxx, cur)
        
        return maxx
        