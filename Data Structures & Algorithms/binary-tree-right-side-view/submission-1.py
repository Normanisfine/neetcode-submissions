# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        stack = []
        out = []
        stack.append((root, 0))

        while stack:
            node, cur_h = stack.pop()
            if cur_h == len(out):
                out.append(node.val)
            if node.left:
                stack.append((node.left, cur_h+1))
            if node.right:
                stack.append((node.right, cur_h+1))
            
        return out

        