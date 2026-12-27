# 1493. Longest Subarray of 1's After Deleting One Element

**Difficulty**: Medium
**Topic**: Sliding Window


## Explanation
    I use a sliding window to find the longest subarray that contains at most one zero. As I move through the array, I count the zeros in the current window. If I find more than one zero, I move the left pointer forward until there is only one zero left. I keep track of the largest valid window I find. Finally, I subtract one because the problem requires me to delete exactly one element, even if the window contains no zeros.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I go through the array once, and the left pointer also moves forward at most n times. 
    - **Space Complexity: O(1)**: I only use a few variables to track the window size, zero count, and longest subarray.
## Edge Cases
    If the array contains only ones, I still subtract one because I must delete an element. If the array contains only zeros, deleting one element leaves no ones, so the answer is 0. If the array has exactly one zero, I can delete that zero and keep all the remaining ones.
