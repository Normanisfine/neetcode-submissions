class Solution:

    def encode(self, strs: List[str]) -> str:
        out = [] #[len, "#", string]
        for s in strs:
            out.append(str(len(s)))
            out.append("#")
            out.append(s)
        return "".join(out)

    def decode(self, s: str) -> List[str]:
        out = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            l = int(s[i:j])
            out.append(s[j+1: j+1+l])
            i = j + 1 + l
        return out
