from collections import deque
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        max_sum = float('-inf')
        max_level = 1
        level = 1
        queue = deque([root])

        while queue:
            curr_sum = 0

            for i in range(len(queue)):
                node = queue.popleft()
                curr_sum += node.val

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                

            if max_sum < curr_sum:
                max_sum = curr_sum
                max_level = level
            
            level += 1

        return max_level