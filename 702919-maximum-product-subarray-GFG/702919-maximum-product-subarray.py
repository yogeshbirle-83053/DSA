class Solution:
	def maxProduct(self, arr):
		# code here
		
		i = 0
		minending = arr[0]
		maxending = arr[0]
		
		maxproduct = arr[0]
		
		for i in range(1,len(arr)):
		    v1 = arr[i]
		    v2 = minending * arr[i]
		    v3 = maxending * arr[i]
		    
		    minending = min(v1,min(v2,v3))
		    
		    maxending = max(v1,max(v2,v3))
		    
		    maxproduct = max(maxproduct, max(minending,maxending))
		
		return maxproduct

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna