# LeetCode Problem: First Matching Character From Both Ends
# Link: https://leetcode.com/problems/first-matching-character-from-both-ends/
# Difficulty: Easy
# Language: python3

class Solution:
    def firstMatchingIndex(self, s: str) -> int:

        left = 0
        right = len(s)-1

        while left <= right:
            if s[left] == s[right]:
                return left
            
            left+=1
            right-=1
        
        return -1
        

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna