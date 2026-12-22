# 283. Move Zeroes

**Difficulty**: Easy
**Topic**: Two Pointers


## Explanation
    I use a pointer called left to keep track of where the next non-zero number should go and a count variable to keep track of how many zeros I find. I go through the array and whenever I find a non-zero number, I move it to the left position and move the pointer forward. If I find a zero, I simply increase the count. After going through the array, I use another loop to fill the remaining positions at the end with zeros. This way, I move all non-zero numbers to the front while keeping their original order and place all zeros at the end.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I go through the array once to move the non-zero numbers and use another loop to add the zeros. Both loops together take linear time.
    - **Space Complexity: O(1)**: I modify the original array directly and only use a few variables, without creating another list.
## Edge Cases
    An array with no zeros, such as [1, 2, 3], stays unchanged because I only move non-zero numbers. An array containing only zeros, such as [0, 0, 0], remains the same because the count includes every element. Multiple zeros between non-zero numbers, such as [0, 1, 0, 3, 12], are moved to the end while the order of the non-zero numbers is preserved.
   