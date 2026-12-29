class Solution:
    def pivotIndex(self, nums: list[int]) -> int:

        left = 0
        total = sum(nums)

        for i in range(len(nums)):

            right = total - nums[i] - left

            if left == right:
                return i
            
            left += nums[i]
        return -1
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna