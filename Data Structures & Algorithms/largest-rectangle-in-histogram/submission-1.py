class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        heights.append(0)   # force pop to the last real height
        stack = []          # store the increasing order index
        max_area = 0

        for i, h in enumerate(heights):
            while stack and h <= heights[stack[-1]]:
                top_h = heights[stack.pop()]
                left = stack[-1] + 1 if stack else 0
                max_area = max(max_area, (i - left) * top_h)
            stack.append(i)

        return max_area
