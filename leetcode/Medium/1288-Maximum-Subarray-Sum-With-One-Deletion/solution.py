# LeetCode Problem: Maximum Subarray Sum with One Deletion
# Link: https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/
# Difficulty: Medium
# Language: python3

class Solution:
    def maximumSum(self, arr: list[int]) -> int:
  # arr = [1,-2,-2,3]

        nodelete = arr[0]
        onedelete = float('-inf')
        result = arr[0]

        for i in range(1,len(arr)):
            prevNoDelete = nodelete
            preOneDelete = onedelete

            nodelete = max(nodelete+arr[i], arr[i])

            v2 = 0
            if preOneDelete == float('-inf'):
                v2 = arr[i]
            else:
                v2 = preOneDelete + arr[i]

            onedelete = max(v2,prevNoDelete)

            result = max(result, max(onedelete, nodelete))

        return result
                    

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna