# LeetCode Problem: Reverse Words in a String III
# Link: https://leetcode.com/problems/reverse-words-in-a-string-iii/
# Difficulty: Easy
# Language: python3

class Solution:
    def reverseWords(self, s: str) -> str:

        words = s.split()
        result = []

        for word in words:
            reverse = ''

            for char in word:
                reverse = char +  reverse
            
            result.append(reverse)
        
        return ' '.join(result)


        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna