# LeetCode Problem: Traffic Signal Color
# Link: https://leetcode.com/problems/traffic-signal-color/
# Difficulty: Easy
# Language: python3

class Solution:
    def trafficSignal(self, timer: int) -> str:
        
        if timer == 0:
            return 'Green'
        elif timer == 30:
            return 'Orange'
        elif timer > 30 and timer <= 90:
            return 'Red'
        else:
            return 'Invalid'

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna