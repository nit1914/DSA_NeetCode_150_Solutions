import heapq

class Solution:
    def minInterval(self, intervals, queries):
        intervals.sort()
        queries_sorted = sorted(queries)

        heap = []  # (interval_length, right_endpoint)
        result = {}
        i = 0

        for q in queries_sorted:
            # Add intervals whose left endpoint <= query
            while i < len(intervals) and intervals[i][0] <= q:
                left, right = intervals[i]
                length = right - left + 1
                heapq.heappush(heap, (length, right))
                i += 1

            # Remove intervals that don't contain query
            while heap and heap[0][1] < q:
                heapq.heappop(heap)

            # Smallest valid interval
            result[q] = heap[0][0] if heap else -1

        return [result[q] for q in queries]