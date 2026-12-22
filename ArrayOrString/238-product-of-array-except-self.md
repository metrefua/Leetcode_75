# 238. Product of Array Except Self

**Difficulty**: Easy
**Topic**: Array/String


## Explanation
    I create an answer list initialized with 1s and use two variables, prefix and suffix, to keep track of the products before and after each position. In the first loop, I store the product of all elements to the left of the current index in answer, then update prefix. In the second loop, I move from right to left, multiply each answer value by the product of all elements to its right, and update suffix. This way, I get the product of every element except the current one without using division.

## Complexity Analysis
    - **Time Complexity: O(n)**: I traverse the array twice, once from left to right and once from right to left. Both loops take linear time.
    - **Space Complexity: O(1) auxiliary space (O(n) including the output array)**: I only use prefix and suffix as extra variables. The answer list is the required output, so it is not counted as extra space.
## Edge Cases
    - Zeros, such as [1, 2, 0, 4], are handled naturally because I multiply the prefix and suffix products without using division. Multiple zeros, such as [0, 2, 0, 4], result in all zeros because every product except one still contains a zero. Negative numbers need no special handling because multiplication works normally with negative values.
   