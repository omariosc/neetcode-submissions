# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        maxSum = root.val

        def dfs(node):
            nonlocal maxSum

            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)
            nodeSum = node.val + max(0, left) + max(0, right)
            if nodeSum > maxSum:
                maxSum = nodeSum
            return nodeSum

        dfs(root)
        return maxSum