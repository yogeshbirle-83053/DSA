# LeetCode Problem: Find Numbers with Even Number of Digits
# Link: https://leetcode.com/problems/find-numbers-with-even-number-of-digits/
# Difficulty: Easy
# Language: python3

class Solution:
    def findNumbers(self, nums: list[int]) -> int:

        count = 0

        for i in nums:

            digit = int(math.log10(i)) + 1

            if digit % 2 == 0:
                count += 1
        
        return count

        