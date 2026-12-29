# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        
        def countPaths(node, curr_sum):
            if not node:
                return 0
            curr_sum += node.val
            count = 0

            if curr_sum == targetSum:
                count += 1

            count += countPaths(node.left, curr_sum)
            count += countPaths(node.right, curr_sum)

            return count
        
        def dfs(node):
            if not node:
                return 0
            count = countPaths(node, 0)

            count += dfs(node.left)
            count += dfs(node.right)

            return count
        
        return dfs(root)
