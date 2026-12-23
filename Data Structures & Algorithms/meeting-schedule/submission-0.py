"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.end)
        prev_end = float("-inf")

        for interval in intervals:
            start, end = interval.start, interval.end

            if start < prev_end:
                return False
            
            prev_end = end
        
        return True