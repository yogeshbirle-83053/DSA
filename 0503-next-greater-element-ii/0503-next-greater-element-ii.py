class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        result = []
        for i in range(len(nums)):
            next_greater = -1

            for j in range(1,len(nums)):
                k = (i+j) % len(nums)
                
                if nums[j] > nums[i]:
                    next_greater = nums[j]
                    break
            
            result.append(next_greater)
        
        return result
            


        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna