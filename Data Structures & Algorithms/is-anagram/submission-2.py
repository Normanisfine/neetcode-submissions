class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ds, dt = {}, {}

        if len(s) != len(t):
            return False

        for a, b in zip(s,t):
            ds[a] = ds.get(a,0) + 1
            dt[b] = dt.get(b,0) + 1

        return ds == dt

