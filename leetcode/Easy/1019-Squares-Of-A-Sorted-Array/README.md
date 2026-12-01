# Squares of a Sorted Array

**Difficulty:** Easy  
**Topics:** Array, Two Pointers, Sorting  
**LeetCode URL:** [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/)

## Problem Description

<p>Given an integer array <code>nums</code> sorted in <strong>non-decreasing</strong> order, return <em>an array of <strong>the squares of each number</strong> sorted in non-decreasing order</em>.</p>

<p>&nbsp;</p>

## Examples

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [-4,-1,0,3,10]
<strong>Output:</strong> [0,1,9,16,100]
<strong>Explanation:</strong> After squaring, the array becomes [16,1,0,9,100].
After sorting, it becomes [0,1,9,16,100].
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> nums = [-7,-3,2,3,11]
<strong>Output:</strong> [4,9,9,49,121]
</pre>

## Constraints

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code><span>1 &lt;= nums.length &lt;= </span>10<sup>4</sup></code></li>
	<li><code>-10<sup>4</sup> &lt;= nums[i] &lt;= 10<sup>4</sup></code></li>
	<li><code>nums</code> is sorted in <strong>non-decreasing</strong> order.</li>
</ul>

<p>&nbsp;</p>
<strong>Follow up:</strong> Squaring each element and sorting the new array is very trivial, could you find an <code>O(n)</code> solution using a different approach?

## Solution

```python3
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
```

---
<div align="center">

**🔄 Synced with [CommitSync](https://www.google.com/search?q=CommitSync+extension)**

*Automatically organized and synced by CommitSync.*

</div>
