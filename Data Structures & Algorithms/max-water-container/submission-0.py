class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        max_vol = 0
        while l < r:
            l_h = heights[l]
            r_h = heights[r]
            max_vol = max(max_vol, min(l_h, r_h) * (r - l))
            if l_h <= r_h:
                l += 1
            else:
                r -= 1
        return max_vol
