class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        MAX_INDEX = len(nums)-1
        products = [1 for _ in range(MAX_INDEX+1)]
        prefix = 1
        postfix = 1
        for i in range(MAX_INDEX):
            prefix *= nums[i] 
            products[i+1] *= prefix
        for i in range(MAX_INDEX, 0, -1):
            postfix *= nums[i]
            products[i-1] *= postfix
        return products