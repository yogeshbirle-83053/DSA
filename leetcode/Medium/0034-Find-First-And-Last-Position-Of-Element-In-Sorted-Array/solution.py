# LeetCode Problem: Find First and Last Position of Element in Sorted Array
# Link: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
# Difficulty: Medium
# Language: python3

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        result = []

        # First occurrence
        start = 0
        end = len(nums) - 1
        first = -1

        while start <= end:

            mid = (start + end) // 2

            if nums[mid] == target:
                first = mid
                end = mid - 1

            elif nums[mid] < target:
                start = mid + 1

            else:
                end = mid - 1

        # Last occurrence
        start = 0
        end = len(nums) - 1
        last = -1

        while start <= end:

            mid = (start + end) // 2

            if nums[mid] == target:
                last = mid
                start = mid + 1

            elif nums[mid] < target:
                start = mid + 1

            else:
                end = mid - 1

        return [first, last]