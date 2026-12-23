# 643. Maximum Average Subarray I

**Difficulty**: Easy
**Topic**: Sliding Window


## Explanation
    I use a sliding window to find the maximum average of any subarray of length k. First, I calculate the sum of the first k elements and use it to get the initial average. Then, instead of calculating the sum again for every new window, I subtract the element that is leaving the window and add the new element coming in. This saves time because I only update the previous sum. I calculate the average after each move and keep track of the highest one.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I go through the array once. Each window takes constant time to update its sum and average.
    - **Space Complexity: O(1)**: I only use a few variables to store the window positions, sum, and maximum average.
## Edge Cases
    If k equals the length of the array, I only have one possible window, so the initial average is returned. If the array contains negative numbers, the code still works because I compare the averages correctly. When k is 1, each individual element becomes its own window, and I return the largest element.