# LeetCode Problem: Single Number
# Link: https://leetcode.com/problems/single-number/
# Difficulty: Easy
# Language: python3

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        
        ans = 0
        for i in nums:
            ans ^= i
        return ans
        


      