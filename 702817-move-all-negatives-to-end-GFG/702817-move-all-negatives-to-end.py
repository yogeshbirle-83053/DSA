class Solution:
    def segregateElements(self, arr):
        # code here
        pos = []
        neg = []
        
        for i in arr:
            if i < 0:
                neg.append(i)
            else:
                pos.append(i)
        
        arr[:] = pos + neg

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna