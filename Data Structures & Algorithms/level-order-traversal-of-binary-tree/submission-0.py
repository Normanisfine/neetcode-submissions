# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        d = defaultdict(list) #{h:[nodes.val]}
        stack = []
        stack.append((root, 0))

        while stack:
            node, h = stack.pop()
            d[h].append(node.val)
            if node.right:
                stack.append((node.right, h+1))
            if node.left:
                stack.append((node.left, h+1))
        return list(d.values())
        