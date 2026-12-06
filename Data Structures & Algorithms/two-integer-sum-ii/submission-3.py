class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers)-1
        while True:
            two_sum = numbers[l] + numbers[r]
            if two_sum > target:
                # Binary search
                if numbers[l] + numbers[(r-l)//2] > target:
                    r = (r-l)//2
                else:
                    r -= 1
            elif two_sum < target:
                # Binary search
                if numbers[(l+r)//2] + numbers[r] < target:
                    l = (l+r)//2
                else:
                    l += 1
            else:
                return [l+1, r+1]