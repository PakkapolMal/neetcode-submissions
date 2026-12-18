class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l <= r:
            m = (l + r) // 2
            print(nums[l], nums[m], nums[r])
            if nums[m] == target:
                return m

            if nums[l] <= nums[m]:  # sorted
                if nums[l] <= target < nums[m]: r = m - 1   # in range
                else: l = m + 1
            else:   # unsorted
                if nums[m] < target <= nums[r]: l = m + 1   # in range
                else: r = m - 1

        return -1