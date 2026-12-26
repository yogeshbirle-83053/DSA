# LeetCode Problem: Sqrt(x)
# Link: https://leetcode.com/problems/sqrtx/
# Difficulty: Easy
# Language: python3

class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x
        
        left = 1
        right = x

        while left <= right:

            mid = (left + right)//2

            if mid * mid == x:
                return mid
            
            elif mid * mid < x:
                left = mid + 1
            
            else:
                right = mid -1
            
        return right
            

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna