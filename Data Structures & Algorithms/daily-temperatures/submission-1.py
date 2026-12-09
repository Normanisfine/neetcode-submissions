class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        dp = [0] * n

        for i in range(n-2, -1, -1):
            j = i + 1
            while j < n:
                if temperatures[j] > temperatures[i]:
                    dp[i] = j - i
                    break
                elif dp[j] == 0:
                    break
                    continue
                else:#dp[j] ! = 0
                    j = j + dp[j]
        return dp


