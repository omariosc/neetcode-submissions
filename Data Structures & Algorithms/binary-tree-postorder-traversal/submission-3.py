class Solution:
    def postorderTraversal(self, root):
        res=[]
        stack=[(root,False)]
        while stack:
            node,visited=stack.pop()
            if not node:
                continue
            if visited:
                res.append(node.val)
            else:
                stack.append((node,True))
                stack.append((node.right,False))
                stack.append((node.left,False))
        return res