# 1004. Max Consecutive Ones III

**Difficulty**: Medium
**Topic**: Sliding Window


## Explanation
    I use a sliding window to find the longest subarray that contains at most k zeros. As I move through the array, I count how many zeros are inside my current window. Whenever the number of zeros becomes greater than k, I move the left pointer forward until the window becomes valid again. Each time I shrink the window, I decrease the current length and update the zero count if the element leaving is a zero. I keep updating max_ones to store the longest valid window I have found.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I move through the array once with the right pointer, and the left pointer also moves forward at most n times.
    - **Space Complexity: O(1)**: I only use a few variables to track the window, zero count, and maximum length.
## Edge Cases
    If k is 0, I cannot flip any zeros, so the answer is simply the longest consecutive sequence of ones. If the array contains only zeros and k is equal to its length, I can flip all of them, so the answer is the entire array length. If the array contains only ones, the answer is also the entire array length because no flips are needed.
