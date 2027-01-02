class Solution:
    def secondHighest(self, s: str) -> int:

        my_set = set()

        for i in s:
            if i.isdigit():
                my_set.add(int(i))

    
        largest = -1
        second = -1

        for i in my_set:
            if i > largest:
                second = largest
                largest = i
                
            elif i > second:
                second = i
            
        return second
        
        



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna