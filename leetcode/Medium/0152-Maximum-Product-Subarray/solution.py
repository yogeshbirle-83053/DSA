# LeetCode Problem: Maximum Product Subarray
# Link: https://leetcode.com/problems/maximum-product-subarray/
# Difficulty: Medium
# Language: python3

class Solution:
    def maxProduct(self, nums: list[int]) -> int:

        i = 0
        minending = nums[0]
        maxending = nums[0]
        maxproduct = nums[0]

        for i in range(1,len(nums)):
            v1 = nums[i]
            v2 = minending * nums[i]
            v3 = maxending * nums[i]

            minending = min(v1,min(v2,v3))

            maxending = max(v1,max(v2,v3))

            maxproduct = max(maxproduct, maxending)
        
        return maxproduct
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna