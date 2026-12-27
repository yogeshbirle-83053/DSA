# LeetCode Problem: Toggle Light Bulbs
# Link: https://leetcode.com/problems/toggle-light-bulbs/
# Difficulty: Easy
# Language: python3

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
        freq = {}
        result = []

        for i in range(len(bulbs)):

            if bulbs[i] not in freq:
                freq[bulbs[i]] = 1
            
            else:
                freq[bulbs[i]]+=1
        
        for j in freq:
            if freq[j] % 2 == 1:
                result.append(j)
        
        result.sort()

        return result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna