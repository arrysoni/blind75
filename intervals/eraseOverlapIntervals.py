"""
Non-overlapping Intervals
Medium

Given an array of intervals intervals where intervals[i] = [start_i, end_i], return the minimum number of intervals you need to remove to make the rest of the intervals non-overlapping.

Note: Intervals are non-overlapping even if they have a common point. For example, [1, 3] and [2, 4] are overlapping, but [1, 2] and [2, 3] are non-overlapping.

Example 1:
Input: intervals = [[1,2],[2,4],[1,4]]
Output: 1
Explanation: After [1,4] is removed, the rest of the intervals are non-overlapping.

Example 2:
Input: intervals = [[1,2],[2,4]]
Output: 0

Constraints:
1 <= intervals.length <= 100,000
intervals[i].length == 2
-50000 <= starti < endi <= 50000

"""

class Solution:
    def eraseOverlapIntervals(self, intervals):

        intervals.sort()
        res = 0
        prevEnd = intervals[0][1]

        for start, end in intervals[1:]:

            if start >= prevEnd:
                prevEnd = end
            else:
                res += 1
                prevEnd = min(end, prevEnd)
        
        return res

intervals1 = [[1,2],[2,4],[1,4]]
print(Solution().eraseOverlapIntervals(intervals1))

intervals2 = [[1,2],[2,4]]
print(Solution().eraseOverlapIntervals(intervals2))

intervals3 = [[1,100],[11,22],[1,11],[2,12]]
print(Solution().eraseOverlapIntervals(intervals3))
        