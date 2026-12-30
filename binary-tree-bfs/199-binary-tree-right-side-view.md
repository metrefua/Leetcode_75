# 199. Binary Tree Right Side View

**Difficulty**: Medium
**Topic**: Tree / BFS / DFS / Binary Tree

## Explanation

I use BFS (Breadth-First Search) to visit the tree level by level. I start by putting the root into a queue. For each level, I process all the nodes currently in the queue and keep updating right_side with the node I'm visiting. Since I add each node's left child before its right child, the last node processed at that level is the rightmost node. After finishing the level, I add that node's value to res. I repeat this until the queue is empty, then return the result.

## Complexity Analysis

- **Time Complexity: O(n)**: I visit every node exactly once, and each visit takes constant time.
- **Space Complexity: O(n)**: The queue can hold up to O(n) nodes in the widest level of the tree. The result list can also contain up to O(n) values.

## Edge Cases

I handle an empty tree by returning an empty list because right_side never gets a value to append. If the tree has only one node, I return just the root value. For a tree where some levels have only left or right children, I still capture the last node visited at each level, so the right-side view remains correct.