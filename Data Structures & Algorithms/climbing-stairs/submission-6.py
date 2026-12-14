class Solution:
    def climbStairs(self, n: int) -> int:
        # if n <= 1:
        #     return n
        # mem = [1] * n
        # mem[1] = 2
        # for i in range(2, n):
        #     mem[i] = mem[i-1] + mem[i-2]
        # return mem[-1]
        from functools import cache
        @cache
        def dfs(i):
            if i <= 1:
                return 1
            return dfs(i-1) + dfs(i-2)
        return dfs(n)

        