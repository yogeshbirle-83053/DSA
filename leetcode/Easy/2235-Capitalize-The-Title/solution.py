# LeetCode Problem: Capitalize the Title
# Link: https://leetcode.com/problems/capitalize-the-title/
# Difficulty: Easy
# Language: python3

class Solution:
    def capitalizeTitle(self, title: str) -> str:
        title = title.split(" ")
        
        for i, word in enumerate(title):
            if len(word) < 3:
                title[i] = word.lower()
            else:
                title[i] = word.capitalize()
        
        return ' '.join(title)
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna