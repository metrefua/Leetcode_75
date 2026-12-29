# 872. Leaf-Similar Trees

**Difficulty**: Easy
**Topic**: Binary Tree / Depth-First Search / Recursion


## Explanation
    I use DFS to collect all the leaf nodes from both trees. A leaf node is a node that doesn't have a left or right child. I create a helper function called dfs that explores each tree from left to right. Whenever it reaches a leaf node, I add its value to the corresponding list. After collecting all the leaf values from both trees, I simply compare the two lists. If they contain the same values in the same order, I return True; otherwise, I return False.

## Complexity Analysis
- **Time Complexity: O(n+m)**: I visit every node in both trees once. Here, n and m represent the number of nodes in the two trees.

- **Space Complexity: O(n+m)**: I store the leaf values from both trees. The recursive DFS calls also use stack space depending on the height of each tree.

## Edge Cases
    If both trees are empty, both leaf lists remain empty, so I return True. If a tree contains only one node, that node is considered a leaf, so its value is added to the list. If both trees have the same leaf values but in a different order, I return False because the order of leaf nodes matters.