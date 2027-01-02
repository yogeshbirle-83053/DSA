class Solution:
    def smallestSubWithSum(self, arr, x):
        # code here 
        
        n = len(arr)
        low = 0
        high = 0
        
        sum = 0
        min_sub = float('inf')
        
        while high < n:
            sum += arr[high]
            
            while sum > x:
                
                length = (high - low+1)
                min_sub = min(length, min_sub)
                
                sum -= arr[low]
                low+=1
            
            high+=1
            
        if min_sub == float('inf'):
            return 0
        
        else:
            return min_sub
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna