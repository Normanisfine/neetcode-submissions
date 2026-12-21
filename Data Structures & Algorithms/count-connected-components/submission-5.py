class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if len(edges) == 0:
            return n
        uf = UF(n)
        for u, v in edges:
            uf.union(u,v)
        return uf.comps
        


class UF:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.comps = n
        self.sizes = [1] * n
    
    def find(self, x):
        while x != self.parents[x]:
            self.parents[x] = self.parents[self.parents[x]]
            x = self.parents[x]
        return x
    
    def union(self, a, b):
        ap, bp = self.find(a), self.find(b)
        if bp == ap:
            return False
        if self.sizes[ap] < self.sizes[bp]:
            ap, bp = bp, ap
        self.parents[bp] = self.parents[ap]
        self.sizes[ap] += self.sizes[bp]
        self.comps -= 1
        return True
        