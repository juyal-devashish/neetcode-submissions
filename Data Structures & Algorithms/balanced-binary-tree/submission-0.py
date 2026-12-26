class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced, depth = self.maxDepth(root)
        return balanced

    def maxDepth(self, root: Optional[TreeNode]) -> tuple[bool, int]:
        if root is None:
            return True, 0

        left_balanced, left = self.maxDepth(root.left)
        right_balanced, right = self.maxDepth(root.right)

        balanced = left_balanced and right_balanced and abs(left - right) <= 1

        return balanced, 1 + max(left, right)