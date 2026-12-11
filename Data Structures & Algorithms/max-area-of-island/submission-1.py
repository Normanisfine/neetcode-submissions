class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])
        maxA = 0

        def dfs(r,c):#count area
            if r not in range(rows) or c not in range(cols) or grid[r][c] == 0:
                return 0
            if grid[r][c] == 1:
                grid[r][c] = 0
                return 1 + dfs(r+1, c) + dfs(r-1, c) + dfs(r, c+1) + dfs(r, c-1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    maxA = max(maxA, dfs(r,c))
        
        return maxA

        