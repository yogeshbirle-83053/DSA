# LeetCode Problem: Intersection of Two Arrays
# Link: https://leetcode.com/problems/intersection-of-two-arrays/
# Difficulty: Easy
# Language: python3

class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        
        freq = {}
        result = set()

        for i in range(len(nums1)):
            if nums1[i] not in freq:
                freq[nums1[i]]=1
            else:
                freq[nums1[i]]+=1
        
        for j in range(len(nums2)):
            if nums2[j] in freq:
                result.add(nums2[j])

        
        return list(result)


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna