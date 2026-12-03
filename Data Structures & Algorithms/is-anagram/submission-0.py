class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sh = {}
        th = {}
        def build_hash(in_s, in_h):
            for ch in in_s:
                if ch in in_h:
                    in_h[ch] += 1
                else:
                    in_h[ch] = 1
            return
        build_hash(s,sh)
        build_hash(t,th)
        return sh == th


        