# LeetCode Problem: Jump Game
# Link: https://leetcode.com/problems/jump-game/
# Difficulty: Medium
# Language: python3

class Solution:
    def canJump(self, nums: list[int]) -> bool:

        max_reach = 0

        for i in range(len(nums)):

            if i > max_reach:
                return False
            
            max_reach = max(max_reach , i+nums[i])


            # early exit
            if max_reach >= len(nums)-1:
                return True
        
        return True
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna