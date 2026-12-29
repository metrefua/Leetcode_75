# 1448. Count Good Nodes in Binary Tree

**Difficulty**: Medium
**Topic**: Binary Tree / Depth-First Search / Recursion


## Explanation
    I use DFS to visit every node and keep track of the largest value I've seen along the path from the root to the current node. A node is considered good if its value is greater than or equal to the maximum value seen before it. I start by passing the root's value as maxVal. At each node, I check whether its value is good and increase res if it is. Then I update maxVal if the current node has a larger value and continue exploring its left and right children. After visiting the entire tree, I return the total number of good nodes.

## Complexity Analysis
- **Time Complexity: O(n)**: I visit every node exactly once and perform constant-time operations at each node.

- **Space Complexity: O(h)**: The recursive calls use space based on the height of the tree. In the worst case of an unbalanced tree, this becomes O(n), while a balanced tree uses O(log n).

## Edge Cases
    If the tree contains only the root node, I return 1 because the root is always a good node. If a node has the same value as the maximum value seen before it, I still count it because the condition uses >=. If a node has a smaller value than an ancestor, I don't count it, but I still explore its children because they might contain good nodes.