class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0
        for num in nums_set:
            if num - 1 not in nums_set:
                # Found initial of a sequence
                current = 1
                while num + current in nums_set:
                    current += 1
                longest = max(longest, current)
                if longest > len(nums_set) // 2:
                    return longest
        return longest
