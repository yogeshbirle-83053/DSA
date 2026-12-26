# LeetCode Problem: Intersection of Two Arrays II
# Link: https://leetcode.com/problems/intersection-of-two-arrays-ii/
# Difficulty: Easy
# Language: python3

class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        
        freq = {}
        result = []

        for i in range(len(nums1)):
            if nums1[i] not in freq:
                freq[nums1[i]] = 1
            
            else:
                freq[nums1[i]]+=1
        
        for j in range(len(nums2)):
            if nums2[j] in freq and freq[nums2[j]] > 0:
                result.append(nums2[j])
                freq[nums2[j]]-=1
        
        return result


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna