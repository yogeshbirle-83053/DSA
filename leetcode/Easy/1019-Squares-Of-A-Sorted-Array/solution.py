# LeetCode Problem: Squares of a Sorted Array
# Link: https://leetcode.com/problems/squares-of-a-sorted-array/
# Difficulty: Easy
# Language: python3

class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        # # res = []
        # # for i in nums:
        # #     res.append(i*i)
        # # result = sorted(res)
        # # return result
        # size = len(nums)
        # neg = []
        # pos = []

        # for num in nums:
        #     if num < 0:
        #         neg.append(num)
        #     else:
        #         pos.append(num)
        
        # # if len(neg) == 0:
        # #     return [x*x for x in pos]
        
        # # if len(pos) == 0:
        # #     res = [x*x for x in neg]
        # #     res.reverse()
        # #     return res  
        
        # neg = [x*x for x in neg] [::-1]
        # pos = [x*x for x in pos]
        # n,m = len(neg),len(pos)

        # res = []
        # i = j = 0
        # while i<n and j<m:
        #     if neg[i] <= pos[j]:
        #         res.append(neg[i])
        #         i+=1
        #     else:
        #         res.append(pos[j])
        #         j+=1
        
        # while i<n:
        #     res.append(neg[i])
        #     i+=1
        # while j<m:
        #     res.append(pos[j])
        #     j+=1
        
        # return res

        result = [0]*len(nums)
        res = len(result)-1

        left = 0
        right = len(nums)-1
      
        while left <= right:
           l = nums[left]*nums[left]
           r = nums[right]*nums[right]

           if l < r:
            result[res]=r
            right-=1
            res-=1
           else:
            result[res]=l
            left+=1
            res-=1
          
    
        return result




# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna