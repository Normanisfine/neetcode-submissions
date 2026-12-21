class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if len(edges) == 0:
            return 0
        comps = 0
        visit = set()
        graph = defaultdict(list)

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        def dfs(i):
            if i in visit:
                return
            visit.add(i)
            
            for nei in graph[i]:
                dfs(nei)
        
        for node in range(n):
            if node not in visit:
                dfs(node)
                comps += 1

        return comps