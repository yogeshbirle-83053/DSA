# LeetCode Problem: Second Largest Digit in a String
# Link: https://leetcode.com/problems/second-largest-digit-in-a-string/
# Difficulty: Easy
# Language: python3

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
        
        

