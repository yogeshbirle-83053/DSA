# Second Largest Digit in a String

**Difficulty:** Easy  
**Topics:** Hash Table, String  
**LeetCode URL:** [Second Largest Digit in a String](https://leetcode.com/problems/second-largest-digit-in-a-string/)

## Problem Description

<p>Given an alphanumeric string <code>s</code>, return <em>the <strong>second largest</strong> numerical digit that appears in </em><code>s</code><em>, or </em><code>-1</code><em> if it does not exist</em>.</p>

<p>An <strong>alphanumeric</strong><strong> </strong>string is a string consisting of lowercase English letters and digits.</p>

<p>&nbsp;</p>

## Examples

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;dfa12321afd&quot;
<strong>Output:</strong> 2
<strong>Explanation:</strong> The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;abc1111&quot;
<strong>Output:</strong> -1
<strong>Explanation:</strong> The digits that appear in s are [1]. There is no second largest digit. 
</pre>

## Constraints

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 500</code></li>
	<li><code>s</code> consists of only lowercase English letters and digits.</li>
</ul>

## Solution

```python3
# LeetCode Problem: Second Largest Digit in a String
# Link: https://leetcode.com/problems/second-largest-digit-in-a-string/
# Difficulty: Easy
# Language: python3

class Solution:
    def secondHighest(self, s: str) -> int:

        my_set = set()

        for i in s:
            if i.isdigit():
                my_set.add(int(i))

    
        largest = -1
        second = -1

        for i in my_set:
            if i > largest:
                second = largest
                largest = i
                
            elif i > second:
                second = i
            
        return second
        
        


```

---
<div align="center">

**🔄 Synced with [CommitSync](https://www.google.com/search?q=CommitSync+extension)**

*Automatically organized and synced by CommitSync.*

</div>
