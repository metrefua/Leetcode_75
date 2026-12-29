# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        longest = 0
        def maxZigZag(node, direction, count):
            if not node:
                return 0
            nonlocal longest
            longest = max(longest, count)

            if direction == "left":
                maxZigZag(node.left, "left", 1)
                maxZigZag(node.right, "right", count + 1)
            else:
                maxZigZag(node.left, "left", count + 1)
                maxZigZag(node.right, "right", 1)
        
        maxZigZag(root.left, "left", 1)
        maxZigZag(root.right, "right", 1)
        return longest