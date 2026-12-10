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
        q = deque()
        q.append((root, 0))

        while q:
            node, h = q.popleft()
            d[h].append(node.val)
            if node.left:
                q.append((node.left, h+1))
            if node.right:
                q.append((node.right, h+1))
            
        return list(d.values())
        