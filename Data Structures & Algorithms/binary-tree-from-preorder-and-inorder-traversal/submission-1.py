# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        d = {val: idx for idx, val in enumerate(inorder)}
        self.pre_idx = 0

        def dfs(l, r):# l is the startig index in inorder, r is end in inorder
            if l > r:
                return None
            root = TreeNode(preorder[self.pre_idx])
            mid = d[preorder[self.pre_idx]]

            self.pre_idx += 1

            root.left = dfs(l, mid-1)
            root.right = dfs(mid + 1, r)
            return root
        return dfs(0, len(inorder) - 1)            
