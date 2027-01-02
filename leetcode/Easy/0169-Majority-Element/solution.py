# LeetCode Problem: Majority Element
# Link: https://leetcode.com/problems/majority-element/
# Difficulty: Easy
# Language: python3

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        
        n = len(nums)
        count = 0

        for i in range(n):
            if count == 0:
                voter = nums[i]
                count+=1
            
            elif voter == nums[i]:
                count+=1
            
            else:
                count-=1
        
        return voter