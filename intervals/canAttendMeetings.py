"""
Meeting Rooms
Easy

Given an array of meeting time interval objects consisting of start and end times [[start_1,end_1],[start_2,end_2],...] (start_i < end_i), determine if a person could add all meetings to their schedule without any conflicts. The intervals may be provided in any order.

Note: (0,8),(8,10) is not considered a conflict at 8

Example 1:
Input: intervals = [(0,30),(5,10),(15,20)]
Output: false

Explanation:
(0,30) and (5,10) will conflict
(0,30) and (15,20) will conflict

Example 2:
Input: intervals = [(5,8),(9,15)]
Output: true

Constraints:
0 <= intervals.length <= 500
0 <= intervals[i].start < intervals[i].end <= 1,000,000
"""

class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end


class Solution:
    def canAttendMeetings(self, intervals):

        if not intervals:
            return True
            
        intervals.sort(key=lambda i: i.start)
        prevEnd = intervals[0].end

        for i in intervals[1:]:

            if (i.start < prevEnd):
                return False
            prevEnd = i.end

        return True


def make(pairs):
    return [Interval(s, e) for s, e in pairs]

intervals1 = make([(0,30),(5,10),(15,20)])
print(Solution().canAttendMeetings(intervals1))   # False

intervals2 = make([(5,8),(9,15)])
print(Solution().canAttendMeetings(intervals2))   # True

intervals3 = make([(5,8),(9,15),(14,30)])
print(Solution().canAttendMeetings(intervals3))   # False (9,15) and (14,30) overlap

intervals4 = make([(0,8),(8,10)])
print(Solution().canAttendMeetings(intervals4))   # True, touching at 8 is fine

print(Solution().canAttendMeetings([]))           # True

