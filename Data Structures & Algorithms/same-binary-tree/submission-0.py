# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        stack = [(p, q)]

        while stack:
            node_a, node_b = stack.pop()

            # Both nodes are missing, so this pair matches.
            if node_a is None and node_b is None:
                continue

            # Only one node is missing, so the trees differ.
            if node_a is None or node_b is None:
                return False

            # The values at this position must match.
            if node_a.val != node_b.val:
                return False

            # Compare the children in the same positions.
            stack.append((node_a.left, node_b.left))
            stack.append((node_a.right, node_b.right))

        return True