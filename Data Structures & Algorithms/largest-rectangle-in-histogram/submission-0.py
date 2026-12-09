class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # (start_index, height)
        maxArea = 0

        for i, h in enumerate(heights):
            start = i
            while stack and h < stack[-1][1]:
                cur_i, cur_h = stack.pop()
                maxArea = max(maxArea, (cur_h) * (i - cur_i))
                start = cur_i
            stack.append((start, h))
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
        return maxArea