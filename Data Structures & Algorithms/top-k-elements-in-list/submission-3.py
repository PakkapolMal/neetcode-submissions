from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for n in nums:
            counts[n] += 1
        sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        counts.clear()
        return [sorted_counts[i][0] for i in range(k)]