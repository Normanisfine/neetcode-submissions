# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = True
        def dfs(node):
            nonlocal balanced
            # return left_h, right_h
            if node is None:
                return 0, 0
            left = max(dfs(node.left))
            right = max(dfs(node.right))
            if balanced is False or abs(left - right) > 1:
                balanced = False
            return left + 1, right + 1
        dfs(root)
        return balanced

        