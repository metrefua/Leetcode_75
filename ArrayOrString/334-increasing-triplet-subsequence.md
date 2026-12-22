# 334. Increasing Triplet Subsequence

**Difficulty**: Medium
**Topic**: Array/String


## Explanation
    I use two variables, first and second, initialized to infinity to keep track of the smallest and second-smallest values in an increasing sequence. I go through the array and update first whenever I find a smaller or equal value. If the current number is greater than first but smaller than or equal to second, I update second. If I find a number greater than both, I know I have found an increasing triplet, so I return True. If I finish the loop without finding one, I return False.

## Complexity Analysis
    - **Time Complexity: O(n)**: I traverse the array once, and each iteration performs a constant number of comparisons and updates.
    - **Space Complexity: O(1)**: I only use two variables, first and second, regardless of the input size.
## Edge Cases
    Duplicates, such as [1, 1, 1, 2, 3], don't incorrectly form an increasing triplet because I use <= when updating the first and second values. A decreasing array, such as [5, 4, 3, 2, 1], returns False because I never find a number greater than both tracked values. Negative numbers need no special handling because the comparisons work the same way.
   