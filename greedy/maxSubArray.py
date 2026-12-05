"""
Maximum Subarray
Medium

Given an array of integers nums, find the subarray with the largest sum and return the sum.

A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:
Input: nums = [2,-3,4,-2,2,1,-1,4]
Output: 8
Explanation: The subarray [4,-2,2,1,-1,4] has the largest sum 8.

Example 2:
Input: nums = [-1]
Output: -1

Constraints:
1 <= nums.length <= 100,000
-10,000 <= nums[i] <= 10,000
"""

class Solution:
    def maxSubArray(self, nums):

        maxSub = nums[0]
        curSum = 0

        for n in nums:

            if curSum < 0:
                curSum = 0

            curSum += n
            maxSub = max(curSum, maxSub)

        return maxSub

nums1 = [2,-3,4,-2,2,1,-1,4]
print(Solution().maxSubArray(nums1))

nums2 = [-1]
print(Solution().maxSubArray(nums2))

nums3 = [1,2,1,0,1]
print(Solution().maxSubArray(nums3))
        