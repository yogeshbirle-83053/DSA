# LeetCode Problem: Kth Distinct String in an Array
# Link: https://leetcode.com/problems/kth-distinct-string-in-an-array/
# Difficulty: Easy
# Language: python3

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        
        freq = {}
        ans = ''

        for i in range(len(arr)):

            if arr[i] not in freq:
                freq[arr[i]] = 1
            
            else:
               freq[arr[i]]+=1
        
        for j in range(len(arr)):

            if freq[arr[j]] == 1:
                k -= 1

                if k == 0:
                    return arr[j]
        
        return ""



