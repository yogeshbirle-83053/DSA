# LeetCode Problem: Missing Number
# Link: https://leetcode.com/problems/missing-number/
# Difficulty: Easy
# Language: python3

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        
        n = len(nums)

        for i in range(n+1):
            if i not in nums:
                return i

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna