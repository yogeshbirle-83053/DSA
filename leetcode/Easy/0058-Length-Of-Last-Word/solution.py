# LeetCode Problem: Length of Last Word
# Link: https://leetcode.com/problems/length-of-last-word/
# Difficulty: Easy
# Language: python3

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        
        count = 0
        for i in range(len(s)-1,-1,-1):
            if s[i] != ' ':
                count+=1
            
            elif s[i] == ' '  and count != 0:
                break
        
        return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna