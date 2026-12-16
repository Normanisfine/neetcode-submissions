class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        uf = UF(n)
        for u, v in edges:
            if not uf.union(u,v):
                return False
        return uf.comps == 1
    
class UF:
    def __init__(self, n):
        self.parent = [i for i in range(n+1)]
        self.sizes = [1] * (n+1)
        self.comps = n
    
    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x
    
    def union(self, a, b):
        ap, bp = self.find(a), self.find(b)
        if ap == bp:
            return False

        if self.sizes[ap] < self.sizes[bp]:
            ap, bp = bp, ap
        self.parent[bp] = self.parent[ap]
        self.sizes[ap] += self.sizes[bp]
        self.comps -= 1
        return True

        