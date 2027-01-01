from collections import deque

class Solution:
    def rightSideView(self, root):
        if not root:
            return []

        queue = deque([root])
        res = []

        while queue:
            for _ in range(len(queue)):
                node = queue.popleft()

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            res.append(node.val)

        return res