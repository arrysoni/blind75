"""
Meeting Rooms II
Medium

Given an array of meeting time interval objects consisting of start and end times [[start_1,end_1],[start_2,end_2],...] (start_i < end_i), find the minimum number of rooms required to schedule all meetings without any conflicts.

Note: (0,8),(8,10) is NOT considered a conflict at 8.

Example 1:
Input: intervals = [(0,40),(5,10),(15,20)]
Output: 2
Explanation:
room1: (0,40)
room2: (5,10),(15,20)

Example 2:
Input: intervals = [(4,9)]
Output: 1

Constraints:
0 <= intervals.length <= 500
0 <= intervals[i].start < intervals[i].end <= 1,000,000
"""

class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end

class Solution:
    def minMeetingRooms(self, intervals):
        
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])

        res = 0
        count = 0

        s = 0
        e = 0

        while s < len(intervals):

            if start[s] < end[e]:
                s += 1
                count += 1
            else:
                e += 1
                count -= 1
            res = max(count, res)

        return res
    
"""
import heapq

class Solution:
    def minMeetingRooms(self, intervals):
        intervals.sort(key=lambda i: i.start)   # 1. handle meetings in start order
        ends = []                               # 2. heap of end times = occupied rooms

        for i in intervals:
            if ends and ends[0] <= i.start:     # 3. room that frees up soonest is free now?
                heapq.heappop(ends)             #    reuse it: remove the old booking
            heapq.heappush(ends, i.end)         # 4. book a room for this meeting

        return len(ends)                        # 5. rooms ever opened       

"""
def make(pairs):
    return [Interval(s, e) for s, e in pairs]

intervals1 = make([(0,40),(5,10),(15,20)])
print(Solution().minMeetingRooms(intervals1))

intervals2 = make([(4,9)])
print(Solution().minMeetingRooms(intervals2))

intervals3 = make([])
print(Solution().minMeetingRooms(intervals3))

