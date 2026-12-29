# 1372. Longest ZigZag Path in a Binary Tree

**Difficulty**: Medium
**Topic**: Staff / Dynamic Programming / Binary Tree / Depth-First Search


## Explanation
I use DFS to track the current zigzag path length. I use direction variable to remember the direction of the previous node. I use count to track the current path length. If the previous node and the current node are opposite direction, I add 1 on the current count. But if they sre same, I start count again with 1 because it starts the zigzag again. To track the longest path I have found so far I use longest variable.

## Complexity Analysis
- **Time Complexity: O(n)**: I visit each node once and perform constant-time at each visit.

- **Space Complexity: O(n)**: The recursive calls use space based on the tree height. In the worst case it takes n(height) times of space.

## Edge Cases
If the tree contains only one node, returns 0 because there is no zigzag to make. If the tree has only left or right child, returns 1. If the tree has several levels, whenever the tree is moving in the same direction, direction repeats, it restarts the count, ensuring that alternating paths are counted.