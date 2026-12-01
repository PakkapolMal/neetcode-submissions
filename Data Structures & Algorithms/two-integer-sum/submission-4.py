class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = dict(enumerate(nums))
        nums_dict = dict(sorted(nums_dict.items(), key=lambda num: num[1]))
        keys = list(nums_dict.keys())
        for i in range(len(nums)-1):
            for j in range(i+1, len(nums)):
                sum = nums_dict[keys[i]] + nums_dict[keys[j]]
                if sum == target:
                    return [min(keys[i], keys[j]), max(keys[i], keys[j])]
                if sum > target:
                    break