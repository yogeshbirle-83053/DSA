# LeetCode Problem: Add Digits
# Link: https://leetcode.com/problems/add-digits/
# Difficulty: Easy
# Language: python3

class Solution:
    def addDigits(self, num: int) -> int:
        while num >= 10:
          
            sum = 0
            while num > 0:
                digite = num%10
                sum+=digite

                num = num//10
            
            num = sum
        
        return num




# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna