# Maximum Absolute Sum of Any Subarray

**Difficulty:** Medium  
**Topics:** Array, Dynamic Programming  
**LeetCode URL:** [Maximum Absolute Sum of Any Subarray](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/)

## Problem Description

<p>You are given an integer array <code>nums</code>. The <strong>absolute sum</strong> of a subarray <code>[nums<sub>l</sub>, nums<sub>l+1</sub>, ..., nums<sub>r-1</sub>, nums<sub>r</sub>]</code> is <code>abs(nums<sub>l</sub> + nums<sub>l+1</sub> + ... + nums<sub>r-1</sub> + nums<sub>r</sub>)</code>.</p>

<p>Return <em>the <strong>maximum</strong> absolute sum of any <strong>(possibly empty)</strong> subarray of </em><code>nums</code>.</p>

<p>Note that <code>abs(x)</code> is defined as follows:</p>

<ul>
	<li>If <code>x</code> is a negative integer, then <code>abs(x) = -x</code>.</li>
	<li>If <code>x</code> is a non-negative integer, then <code>abs(x) = x</code>.</li>
</ul>

<p>&nbsp;</p>

## Examples

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,-3,2,3,-4]
<strong>Output:</strong> 5
<strong>Explanation:</strong> The subarray [2,3] has absolute sum = abs(2+3) = abs(5) = 5.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> nums = [2,-5,1,-4,3,-2]
<strong>Output:</strong> 8
<strong>Explanation:</strong> The subarray [-5,1,-4] has absolute sum = abs(-5+1-4) = abs(-8) = 8.
</pre>

## Constraints

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>-10<sup>4</sup> &lt;= nums[i] &lt;= 10<sup>4</sup></code></li>
</ul>

## Solution

```python3
# LeetCode Problem: Maximum Absolute Sum of Any Subarray
# Link: https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/
# Difficulty: Medium
# Language: python3

class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        i = 0
        max_sum = nums[0]
        min_sum = nums[0]

        current_max_sum = nums[0]
        current_min_sum = nums[0]

        for i in range(1,len(nums)):
            # v1 = current_max_sum + nums[i]
            # v2 = current_min_sum + nums[i]
            # v3 = nums[i]
          
            
            current_max_sum = max(current_max_sum + nums[i], nums[i])
            current_min_sum = min(current_min_sum + nums[i], nums[i])

            max_sum = max(max_sum, current_max_sum)
            min_sum = min(min_sum, current_min_sum)

        # max_sum = abs(max_sum)
        # min_sum = abs(min_sum)
        # result = max(max_sum, min_sum)
        # return result


        return max(abs(max_sum), abs(min_sum))

        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
```

---
<div align="center">

**🔄 Synced with [CommitSync](https://www.google.com/search?q=CommitSync+extension)**

*Automatically organized and synced by CommitSync.*

</div>
