class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        res = [-1] * len(queries)
        i, n = 0, len(intervals)
        heap = []
        
        intervals.sort()
        sorted_queries = sorted((query, i) for i, query in enumerate(queries))

        for query, indx in sorted_queries:
            while i < n and intervals[i][0] <= query:
                start, end = intervals[i]
                size = end - start + 1
                
                heapq.heappush(heap, (size, end)) 
                i += 1
            
            while heap and heap[0][1] < query:
                heapq.heappop(heap)
            
            if heap:
                res[indx] = heap[0][0]

        return res
        