class Solution:
    def findDuplicates(self, arr: list[int]) -> list[int]:
        # code here
        
        
        result = []
        
        for i in range(len(arr)):
            
            index = abs(arr[i]) - 1
            
            if arr[index] < 0:
                result.append(abs(arr[i]))
            
            else:
                arr[index] = -arr[index]
        
        return result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna