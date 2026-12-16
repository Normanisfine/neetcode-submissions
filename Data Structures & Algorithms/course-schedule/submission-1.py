class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)#{i:[]} i -> [], i depends on []
        for a, b in prerequisites:
            graph[a].append(b)

        visited = set()
        visiting = set()

        def dfs(i):
            if i in visiting:
                return False
            if i in visited:
                return True
            visiting.add(i)
            for nei in graph[i]:
                if not dfs(nei):
                    return False
            visiting.remove(i)
            visited.add(i)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False
        return True

        