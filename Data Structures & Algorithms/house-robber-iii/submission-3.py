class Solution:
    def rob(self,root):
        def dfs(node):
            if not node:
                return 0,0
            lr,ls=dfs(node.left)
            rr,rs=dfs(node.right)
            return node.val+ls+rs,max(lr,ls)+max(rr,rs)
        return max(dfs(root))