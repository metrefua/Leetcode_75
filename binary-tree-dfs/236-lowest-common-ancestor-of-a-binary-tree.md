# 236. Lowest Common Ancestor of a Binary Tree

**Difficulty**: Medium
**Topic**: Tree / Binary Tree / Depth-First Search / Binary Lifting / Lowest Common Ancestor 


## Explanation
First I check whether the current node is None or either of p and q and if either condition of true, I return the current node. Otherwise,I recursively search left and right subtrees. If both searches return a node, it means one target was found on each side, so the current node must be their LCA. If only one side returns a node, I pass that result back becuase it means I have found one of the targets or their common ancestor further down the tree.

## Complexity Analysis
- **Time Complexity: O(n)**: I may need to visit every node in the tree to find both targets.

- **Space Complexity: O(n)**: The recursive calls use memory based on the height of the tree. For a balanced tree, this is O(log n), while for a completely one-sided tree, it can reach O(n).

## Edge Cases
If one of the target nodes is the root, I return the root because it is already an ancestor of the other node. If p and q are on different sides of the tree, their lowest common ancestor is the node where the two searches meet. If one target is an ancestor of the other, I return the ancestor itself.