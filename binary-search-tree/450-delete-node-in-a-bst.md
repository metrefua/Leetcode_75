# **450. Delete Node in a BST**

**Difficulty**: Medium
**Topic**: Tree / BST / Binary Tree

## **Explanation**

I use recursion to find the node I want to delete while maintaining the Binary Search Tree property. If the key is smaller than the current node's value, I search the left subtree. If it is greater, I search the right subtree. When I find the node, I handle three possible situations. If it has no left child, I return its right child. If it has no right child, I return its left child. If it has two children, I find the smallest value in its right subtree by moving as far left as possible. I replace the node's value with that smallest value, then recursively delete the original node containing that value. This keeps the BST structure valid.

## **Complexity Analysis**

- **Time Complexity: O(h)**: I may travel down the tree to find the key and then find the smallest node in the right subtree. Both operations take at most O(h), where h is the tree height. For a balanced BST, this is O(log n), while for a skewed tree, it is O(n).
- **Space Complexity: O(h)**: Because I use recursion, each recursive call takes space on the call stack. For a balanced tree, this is O(log n), while for a skewed tree, it can be O(n).

## **Edge Cases**

I handle an empty tree by returning None. If the node has only a left or right child, I return that child so it takes the deleted node's place. If the node is a leaf, both children are None, so I return None. When the node has two children, I use the smallest value from the right subtree to replace it, ensuring the BST ordering remains correct. If the key doesn't exist, the tree stays unchanged.