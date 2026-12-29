# LeetCode Problem: First Unique Character in a String
# Link: https://leetcode.com/problems/first-unique-character-in-a-string/
# Difficulty: Easy
# Language: python3

class Solution:
    def firstUniqChar(self, s: str) -> int:
        
        freq = {}

        for i in range(len(s)):
            if s[i] not in freq:
                freq[s[i]] = 1
            else:
                freq[s[i]]+=1
        
        for j, ch in enumerate(s):
            if freq[ch] == 1:
                return j
                break
        
        return -1