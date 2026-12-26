class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None

        queue = deque([root])

        while queue:
            node = queue.popleft()        # fix 1: take the next node

            temp = node.left
            node.left = node.right
            node.right = temp

            if node.left:                 # fix 2: inside the loop
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return root