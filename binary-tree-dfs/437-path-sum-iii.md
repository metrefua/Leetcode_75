# 437. Path Sum III

**Difficulty**: Medium
**Topic**: Binary Tree / Depth-First Search / Recursion


## Explanation
    I use two recursive functions to count all the paths that add up to targetSum. The first function, countPaths, starts from a given node and explores its left and right subtrees while keeping track of the running sum. Whenever the sum equals targetSum, I increase the count. The second function, dfs, makes sure I don't miss any possible starting point. It visits every node in the tree and calls countPaths from that node to find all valid paths starting there. Finally, I add the results together to get the total number of valid paths.

## Complexity Analysis
- **Time Complexity: O(n²)**: For every node, I call countPaths to explore the paths starting from that node. In the worst case, the tree is unbalanced, and this can take O(n) work for each of the n nodes, giving O(n²).

- **Space Complexity: O(n)**: The recursive calls can go as deep as the height of the tree. In the worst case, an unbalanced tree has a height of n, so the recursion stack uses O(n) space.

## Edge Cases
    If the tree is empty, I return 0 because there are no paths to check. If a node's value alone equals targetSum, I count it as a valid path. Negative numbers are also handled correctly because I check the running sum at every node instead of assuming that the sum always increases. A path can also start or end anywhere in the tree, as long as it moves downward from parent to child.