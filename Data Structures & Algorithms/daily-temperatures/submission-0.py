class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        out = [0] * len(temperatures)
        s = []# [(temp, idx)]

        for i, t in enumerate(temperatures):
            while s and t > s[-1][0]:#find high
                #update out
                cur_t, cur_i = s.pop()
                out[cur_i] = i - cur_i
            #not find high / no waiting days
            s.append((t, i))
        return out

