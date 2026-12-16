class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        output = []
        graph = defaultdict(list)

        for a, b in prerequisites:
            graph[a].append(b)
        
        visiting = set()
        visited = set()

        def dfs(i):
            if i in visiting:
                return []
            if i in visited:
                return True
            visiting.add(i)
            for nei in graph[i]:
                if not dfs(nei):
                    return []
            visiting.remove(i)
            visited.add(i)
            output.append(i)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        return output
        