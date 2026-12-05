"""
Jump Game
Medium

You are given an integer array nums where each element nums[i] indicates your maximum jump length at that position.

Return true if you can reach the last index starting from index 0, or false otherwise.

Example 1:
Input: nums = [1,2,0,1,0]
Output: true
Explanation: First jump from index 0 to 1, then from index 1 to 3, and lastly from index 3 to 4.

Example 2:
Input: nums = [1,2,1,0,1]
Output: false

Constraints:
1 <= nums.length <= 1000
0 <= nums[i] <= 1000
"""

class Solution:
    def canJump(self, nums):

        goal = len(nums) - 1
        
        for i in range(len(nums)-1, -1, -1):

            if (i + nums[i] >= goal):
                goal = i

        return True if goal == 0 else False
        
nums1 = [2, 3, 1, 1, 4]
print(Solution().canJump(nums1))

nums2 = [1,2,0,1,0]
print(Solution().canJump(nums2))

nums3 = [1,2,1,0,1]
print(Solution().canJump(nums3))