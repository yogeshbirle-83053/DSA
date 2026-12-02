class Solution:
    def firstOccurence(self, txt, pat):

        for i in range(len(txt) - len(pat) + 1):

            j = 0

            while j < len(pat) and txt[i+j] == pat[j]:
                j += 1

            if j == len(pat):
                return i

        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna