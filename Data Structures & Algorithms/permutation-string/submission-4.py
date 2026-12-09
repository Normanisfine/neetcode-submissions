class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        target = Counter(s1)
        k = len(s1)
        if k > len(s2):
            return False
        window = Counter(s2[:k])

        l = 0
        for r in range(k, len(s2)):
            if target == window:
                return True
            window[s2[r]] += 1
            window[s2[r-k]] -= 1
            l += 1
        return target == window
            

        