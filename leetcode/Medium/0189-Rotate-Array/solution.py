# LeetCode Problem: Rotate Array
# Link: https://leetcode.com/problems/rotate-array/
# Difficulty: Medium
# Language: python3

class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n

        result = [0] * n

        for i in range(n):
            result[(i + k) % n] = nums[i]

        for i in range(n):
            nums[i] = result[i]
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna