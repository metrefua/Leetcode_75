# 724. Find Pivot Index

**Difficulty**: Easy
**Topic**: Prefix Sum


## Explanation
    I use two variables to keep track of the sums on the left and right sides of the current index. First, I calculate the total sum of the array and subtract the first element to get the right sum for index 0. Since there are no elements on the left side of index 0, the left sum starts at 0. Then I move through the array, adding the previous element to the left sum and removing the current element from the right sum. Whenever both sums are equal, I return that index. If I finish checking the array without finding a match, I return -1.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: Calculating the initial sum takes O(n), and checking the remaining elements takes another O(n). Together, this is still O(n).
    - **Space Complexity: O(1)**: I only use two variables to store the left and right sums.
## Edge Cases
    If the first element is the pivot, the code returns 0 because the left sum is already 0. If the last element is the pivot, the right sum becomes 0, and the code checks it correctly. If no index has equal left and right sums, I return -1. Negative numbers and duplicate values are also handled because I compare the actual sums rather than the values themselves.
