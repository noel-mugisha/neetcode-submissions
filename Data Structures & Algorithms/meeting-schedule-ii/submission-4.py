"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        
        intervals.sort(key=lambda x: x.start)
        heap = []

        for interval in intervals:
            start, end = interval.start, interval.end

            if heap and start >= heap[0]:
                heapq.heappop(heap)
            
            heapq.heappush(heap, end)

        return len(heap)