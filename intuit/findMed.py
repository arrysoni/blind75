"""
Find Median from Data Stream

● Hard

Process a finite sequence of operations on a stream of integers.

["add", value] inserts value into the stream.
["median"] asks for the median of all values inserted so far.
Return the answers to the median operations in their original order. For an odd number of values, the median is the middle value after sorting. For an even number of values, it is the arithmetic mean of the two middle values.

Function
processMedianOperations(operations: String[][]) → double[]
Examples
Example 1
operations = [["add","5"],["median"],["add","1"],["median"],["add","9"],["median"]]
return = [5.0,3.0,5.0]
The sorted stream is [5], then [1,5], then [1,5,9]. Their medians are 5, (1 + 5) / 2 = 3, and 5.

Example 2
operations = [["add","-4"],["add","8"],["median"],["add","8"],["median"],["add","20"],["median"]]
return = [2.0,8.0,8.0]
The three queried stream states have medians 2, 8, and 8. The duplicate value participates independently.

Example 3
operations = [["add","1000000000"],["add","999999999"],["median"]]
return = [999999999.5]
The mean of the two middle values is 999999999.5. Compute the sum without overflowing a 32-bit integer.

Constraints
1 <= operations.length <= 100000.
Each operation is exactly ["add", value] or ["median"].
-10^9 <= value <= 10^9.
Every median operation occurs after at least one add operation.

"""

"""
# -------------------------------------------------------------
# UNDERSTANDING THE QUESTION
# -------------------------------------------------------------
# "add"    -> put a number in
# "median" -> report the middle value of everything added so far
#
# Median reminder:
#   Odd count  -> middle number          [1, 5, 9] -> 5
#   Even count -> average of middle two  [1, 5]    -> 3.0
#
# -------------------------------------------------------------
# THE IDEA
# -------------------------------------------------------------
# The median only cares about the MIDDLE of the numbers.
# So split all the numbers into two halves:
#
#     low half          |        high half
#   [1, 2, 3, (5)]      |      (7), 8, 9
#              ^                ^
#      biggest of low     smallest of high
#
# If I can instantly see the biggest of the low half and the
# smallest of the high half, the median is right there.
#
# A heap gives instant access to its top element:
#   - low  -> MAX-heap (top = biggest of the small numbers)
#   - high -> MIN-heap (top = smallest of the big numbers)
#
# Python's heapq is only a MIN-heap, so for low we store
# NEGATIVE numbers. The smallest negative is then the biggest number.
#
# -------------------------------------------------------------
# RULES WE KEEP TRUE AT ALL TIMES
# -------------------------------------------------------------
# 1. Everything in low <= everything in high
# 2. low has the same size as high, or exactly one more
#
# Then:
#   odd count  -> median = top of low
#   even count -> median = average of both tops
# -------------------------------------------------------------

"""
import heapq
class Solution:
    def processMedianOperations(self, operations):

        low = []
        high = []
        res = []

        for op in operations:

            if op[0] == "add":

                # Extract the number
                num = int(op[1])

                heapq.heappush(low, -num)

                heapq.heappush(high, -heapq.heappop(low))

                if len(high) > len(low):
                    heapq.heappush(low, -heapq.heappop(high))

            else:  # "median"
                if len(low) > len(high):
                    # Odd count: the middle number is the top of low
                    res.append(float(-low[0]))
                else:
                    # Even count: average the two middle numbers
                    res.append((-low[0] + high[0]) / 2)    

        return res 

op1 = [["add","5"],["median"],["add","1"],["median"],["add","9"],["median"]]
print(Solution().processMedianOperations(op1))

op2 = [["add","-4"],["add","8"],["median"],["add","8"],["median"],["add","20"],["median"]]
print(Solution().processMedianOperations(op2))

op3 = [["add","1000000000"],["add","999999999"],["median"]]
print(Solution().processMedianOperations(op3))
        

            
