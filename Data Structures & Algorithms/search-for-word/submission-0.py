class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        DIR = [(1,0), (-1,0), (0,1), (0,-1)]
        n = len(word)
        visit = set()

        def dfs(r, c, i):#i is to check word[i]
            if not (0<=r<ROWS) or not (0<=c<COLS) or (r,c) in visit:
                return False
            visit.add((r,c))
            if board[r][c] == word[i]:
                if i == n - 1:
                    return True
                else:
                    for dr, dc in DIR:
                        nr, nc = r + dr, c + dc
                        if dfs(nr, nc, i + 1):
                            return True
            visit.remove((r,c))
            return False

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r,c,0):
                    return True
        return False
        