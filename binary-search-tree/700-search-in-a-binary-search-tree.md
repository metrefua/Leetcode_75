# **700. Search in a Binary Search Tree**

**Difficulty**: Easy
**Topic**: Tree / Binary Tree / Binary Search Tree

## **Explanation**

I use an iterative approach to search for the target value in the Binary Search Tree. I start from the root and compare the current node's value with the value I'm looking for. If they are equal, I return the current node. If the current value is greater than the target, I move to the left child because smaller values are stored on the left side. Otherwise, I move to the right child because larger values are stored on the right side. I keep repeating this process until I find the value or reach None, which means the value doesn't exist in the tree.

## **Complexity Analysis**

- **Time Complexity: O(h)**: I visit at most one node at each level, where h is the height of the tree. In a balanced BST, this is O(log n), while in the worst case of a skewed tree, it is O(n).
- **Space Complexity: O(1)**: I only use the curr variable to move through the tree, without creating additional data structures.

## **Edge Cases**

I handle an empty tree by returning None because there is no node to search. If the target is at the root, I return it immediately. If the target is smaller or larger than every value in the tree, I eventually reach None and return None.