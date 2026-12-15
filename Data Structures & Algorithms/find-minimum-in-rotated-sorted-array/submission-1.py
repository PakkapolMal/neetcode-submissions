class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while nums[l] > nums[r]:
            m = l + (r - l) // 2
            print(f"l = {nums[l]}, m = {nums[m]}, r = {nums[r]}")
            if nums[m] > nums[l]:
                l = m
            elif nums[m] < nums[r]:
                r = m
            if r == l + 1: break
        return min(nums[l], nums[r])