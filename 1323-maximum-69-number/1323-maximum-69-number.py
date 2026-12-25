class Solution:
    def maximum69Number (self, num: int) -> int:

        digit = list(str(num))

        for i in range(len(digit)):
            if digit[i] == '6':
                digit[i] = '9'
                break
        
        return int(''.join(digit))


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna