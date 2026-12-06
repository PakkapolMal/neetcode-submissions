class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        solutions = set()
        for i in range(len(nums)-2):
            if nums[i] > 0:
                break
            target = -nums[i]
            l, r = i+1, len(nums)-1
            while i < l < r < len(nums):
                two_sum = nums[l] + nums[r]
                if two_sum > target:
                    r -= 1
                elif two_sum < target:
                    l += 1
                else:
                    solutions.add((nums[i], nums[l], nums[r]))
                    l += 1
        solutions = [list(solution) for solution in solutions]
        return solutions