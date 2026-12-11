# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = -float('inf')

        def dfs(node): # reuturn max value of non-split
            if not node:
                return 0
            leftMax = dfs(node.left)
            rightMax = dfs(node.right)
            leftMax = max(leftMax, 0)
            rightMax = max(rightMax,0)

            #upadte if split, but not return
            self.res = max(self.res, node.val + leftMax + rightMax)

            #return no split
            return node.val + max(leftMax, rightMax)
        dfs(root)
        return self.res
        