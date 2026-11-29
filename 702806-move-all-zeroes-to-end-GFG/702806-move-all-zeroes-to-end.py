class Solution:
	def pushZerosToEnd(self, arr: list[int]) -> None:
	    
	    j = 0
	    
	    for i in range(len(arr)):
	        if arr[i] != 0:
	            arr[i],arr[j] = arr[j],arr[i]
	            j+=1
	            
    	# code here
    # 	zero = []
    # 	nonZero = []
    # 	for i in arr:
    # 	    if i == 0:
    # 	        zero.append(i)
    # 	    else:
    # 	        nonZero.append(i)
    # 	arr[:] = nonZero + zero
    

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna