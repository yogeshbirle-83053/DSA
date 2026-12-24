# LeetCode Problem: Maximum Sum Circular Subarray
# Link: https://leetcode.com/problems/maximum-sum-circular-subarray/
# Difficulty: Medium
# Language: python3

class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:

        max_sum = nums[0]
        min_sum = nums[0]

        current_max_sum = nums[0]
        current_min_sum = nums[0]

        sumOfArray = sum(nums)
        res = nums[0]

        for i in range(1,len(nums)):
            
            current_max_sum = max(current_max_sum + nums[i], nums[i])
            current_min_sum = min(current_min_sum + nums[i], nums[i])

            max_sum = max(current_max_sum, max_sum)
            min_sum = min(current_min_sum, min_sum)

        if max_sum < 0:
            return max_sum
        

        circular_subarray = sumOfArray - min_sum

        return max(max_sum,circular_subarray)
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna