# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        d = 0
        def dfs(node):
            nonlocal d
            if node is None:
                return 0
            left_h = dfs(node.left)
            right_h = dfs(node.right)

            d = max(d, left_h + right_h)

            return max(left_h, right_h) + 1
        
        dfs(root)
        return d
        