class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        res = 0
        dp = [[False] * n for _ in range(n)]
        #dp[i][j] is s[i] == s[j]

        for i in range(n):
            for j in range(i+1):
                if s[i] == s[j] and (i-j <=2 or dp[i-1][j+1]):
                    dp[i][j] = True
                    res += 1
        return res