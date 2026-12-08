class Solution:
    def trap(self, height: List[int]) -> int:
        l_max, left_max = [], 0
        r_max, right_max = [0] * len(height), 0
        water = 0

        for l in range(len(height)):
            if height[l] > left_max:
                left_max = height[l]
            l_max.append(left_max)
        
        for r in range(len(height)-1, -1, -1):
            if height[r] > right_max:
                right_max = height[r]
            r_max[r] = right_max
        
        for i in range(len(height)):
            water += min(l_max[i], r_max[i]) - height[i]
        
        return water