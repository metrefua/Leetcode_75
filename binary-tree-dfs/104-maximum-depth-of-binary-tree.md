# 104. Maximum Depth of Binary Tree

**Difficulty**: Easy
**Topic**: Binary Tree / Depth-First Search / Recursion


## Explanation
- I use recursion to find the maximum depth of the tree. First, I check if the current node is empty. If it is, I return 0 because there is no node at that position. Otherwise, I recursively calculate the depth of the left and right subtrees. Once I have both results, I take the larger one and add 1 for the current node. I keep doing this until I reach the end of each branch, and eventually I get the maximum depth of the entire tree.

## Complexity Analysis
- **Time Complexity: O(n)**: I visit every node exactly once to calculate its depth.

- **Space Complexity: O(h)**: The recursive calls use space on the call stack based on the height of the tree. In the worst case, the tree is completely unbalanced, so the space is O(n). For a balanced tree, it is O(log n).

## Edge Cases
    If the tree is empty, I return 0 because it has no nodes. If the tree contains only a root node, I return 1. If the tree is unbalanced, I still get the correct answer because I always choose the deeper subtree before adding the current node.