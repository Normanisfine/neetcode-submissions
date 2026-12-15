class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pac, atl = set(), set()
        ROWS, COLS = len(heights), len(heights[0])
        DIR = [(1,0), (-1,0), (0,1), (0,-1)]

        def dfs(r, c, visit, prevH):
            if not (0<=r<ROWS) or not (0<=c<COLS) or (r,c) in visit or (heights[r][c] <prevH):
                return
            visit.add((r,c))
            for dr, dc in DIR:
                nr = r + dr
                nc = c + dc
                dfs(nr,nc,visit,heights[r][c])

        for c in range(COLS):
            dfs(0, c, pac, heights[0][c])
            dfs(ROWS - 1, c, atl, heights[ROWS-1][c])
        
        for r in range(ROWS):
            dfs(r, 0, pac, heights[r][0])
            dfs(r, COLS-1, atl, heights[r][COLS-1])
        res = []
        
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pac and (r,c) in atl:
                    res.append((r,c))
        return res

        