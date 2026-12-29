# 2130. Maximum Twin Sum of a Linked List

**Difficulty**: Medium
**Topic**: Linked List


## Explanation
    I use two pointers, slow and fast, to find the middle of the linked list. While the fast pointer moves two steps at a time, the slow pointer moves one step at a time. At the same time, I push the values from the first half of the list into a stack. Once the fast pointer reaches the end, the slow pointer is at the beginning of the second half. I then move through the second half and add each node's value to the matching value from the stack. Since a stack follows the last-in, first-out rule, I get the matching nodes in reverse order. I calculate each twin sum and keep track of the largest one in max_num.
    
## Complexity Analysis
    - **Time Complexity: O(n)**: I traverse the first half of the list to fill the stack, then traverse the second half to calculate the twin sums. Together, I visit all nodes once.
    - **Space Complexity: O(n)**: I store the values from the first half of the linked list in the stack, which takes O(n/2), simplified to O(n).
## Edge Cases
    If the list contains only two nodes, they form the only twin pair, so I return their sum. If the list contains negative values, the current initialization of max_num = 0 could give an incorrect result because all twin sums might be negative. However, the problem guarantees that node values are non-negative, so this is not an issue for the given constraints.