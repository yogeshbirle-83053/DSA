class Solution:
    def removeSpaces(self, s):
        # code here
        res = []
        
        for i in range(len(s)):
            if s[i] != ' ':
                res.append(s[i])
        return ''.join(res)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna