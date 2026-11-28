
import heapq

class Solution:
    def minMeetingRooms(self, intervals):
        if not intervals:
            return 0

        # Sort using start attribute
        intervals.sort(key=lambda x: x.start)

        rooms = []

        for meeting in intervals:
            start = meeting.start
            end = meeting.end

            # Reuse an available room
            if rooms and rooms[0] <= start:
                heapq.heappop(rooms)

            heapq.heappush(rooms, end)

        return len(rooms)
