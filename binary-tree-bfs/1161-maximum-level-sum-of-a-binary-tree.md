# 1161. Maximum Level Sum of a Binary Tree

**Difficulty**: Medium\
**Topic**: Tree / BFS / Binary Tree

## Explanation

I use BFS (Breadth-First Search) to visit the tree level by level and calculate the sum of each level. I start by setting max_sum to negative infinity so that even if all the node values are negative, the first level can still become the maximum. For each level, I calculate the sum of its nodes using curr_sum. If the current sum is greater than max_sum, I update max_sum and save the current level number in max_level. After processing each level, I increase level by one. Once the queue is empty, I return max_level, which represents the level with the largest sum.

## Complexity Analysis

- **Time Complexity: O(n)**: I visit every node exactly once and perform constant-time operations for each node.
- **Space Complexity: O(n)**: The queue can hold up to O(n) nodes in the widest level of the tree.

## Edge Cases

I handle a tree with only one node by returning level 1. If all node values are negative, initializing max_sum to negative infinity ensures that the correct level is still selected. If two levels have the same maximum sum, I keep the first one because I only update max_level when the current sum is strictly greater than max_sum.