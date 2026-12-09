class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)#{row:set}
        cols = defaultdict(set)
        sub = defaultdict(set)#sub {(r//3, c//3)}

        for r in range(9):
            for c in range(9):
                cur = board[r][c]
                if cur != ".":
                    if ((cur in rows[r]) 
                    or (cur in cols[c]) 
                    or (cur in sub[(r//3, c//3)])):
                        return False
                rows[r].add(cur)
                cols[c].add(cur)
                sub[r//3, c//3].add(cur)
        return True

        