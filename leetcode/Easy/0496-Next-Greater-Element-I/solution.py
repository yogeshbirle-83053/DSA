# LeetCode Problem: Next Greater Element I
# Link: https://leetcode.com/problems/next-greater-element-i/
# Difficulty: Easy
# Language: python3

class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result = []
        for i in range(len(nums1)):
            next_greater = -1

            for j in range(len(nums2)):
                if nums1[i] == nums2[j]:
                    for k in range(j+1,len(nums2)):
                        if nums1[i] < nums2[k]:
                            next_greater = nums2[k]
                            break
                
            result.append(next_greater)
        
        return result

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna