# LeetCode Problem: Valid Anagram
# Link: https://leetcode.com/problems/valid-anagram/
# Difficulty: Easy
# Language: python3

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s)!=len(t):
            return False
        
        d = {}
        
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        
        for j in t:
            if j not in d:
                return False
            else:
                d[j]-=1

                if d[j] < 0:
                    return False
        return True
                



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna