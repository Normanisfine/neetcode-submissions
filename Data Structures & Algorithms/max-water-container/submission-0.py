class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        out = 0

        while l < r:
            left = heights[l]
            right = heights[r]
            out = max(out, (r-l)*min(left, right))
            if left >= right:
                r -= 1
            else:
                l += 1
        return out
        