class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        output = []
        graph = defaultdict(list)
        degree = [0]* numCourses

        for a, b in prerequisites:
            degree[b] += 1
            graph[a].append(b)
        
        q = deque()
        for i in range(numCourses):
            if degree[i] == 0:
                q.append(i)
        while q:
            cur = q.popleft()
            for nei in graph[cur]:
                degree[nei] -= 1
                if degree[nei] == 0:
                    q.append(nei)
            output.append(cur)
        if len(output) == numCourses:
            return output[::-1]
        else:
            return []
        