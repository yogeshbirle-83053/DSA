# LeetCode Problem: Maximum Absolute Sum of Any Subarray
# Link: https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/
# Difficulty: Medium
# Language: python3

class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        
        i = 0
        max_sum = nums[0]
        min_sum = nums[0]

        current_max_sum = nums[0]
        current_min_sum = nums[0]

        for i in range(1,len(nums)):

            current_max_sum = max(current_max_sum + nums[i], nums[i])
            current_min_sum = min(current_min_sum + nums[i], nums[i])

            max_sum = max(max_sum, current_max_sum)
            min_sum = min(min_sum, current_min_sum)
        
        return max(abs(max_sum), abs(min_sum))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna