# 11. Container With Most Water

**Difficulty**: Medium
**Topic**: Two Pointers


## Explanation
    I use two pointers, left and right, starting at the two ends of the array. I calculate the area between them by multiplying the distance between the two positions by the height of the shorter line, since the shorter line limits how much water the container can hold. I update max_area whenever I find a larger area. After that, I move the pointer pointing to the shorter line inward because keeping it cannot give us a larger area with a shorter width. I repeat this process until the two pointers meet, then return the maximum area I found.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I use a single loop, and in every iteration, one of the pointers moves inward. Each pointer can move at most n times.
    - **Space Complexity: O(1)**: I only use a few variables and don't create any additional data structures.
## Edge Cases
    If the array contains only two heights, such as [1, 2], I calculate the area using those two lines and return it. If all heights are equal, such as [5, 5, 5, 5], the algorithm still checks the possible containers by moving the pointers inward. If the heights are different, I always move the pointer at the shorter line because it is the one limiting the water capacity.