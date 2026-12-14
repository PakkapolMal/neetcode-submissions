from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # h = number of hours
        # k = bananas/hour   << return minimum k eating all bananas
        # k is at least n

        # if h == piles: k must = max(piles)   << upper bound
        # k = 1 when h is very large

        min_k, max_k = 1, max(piles)
        while min_k <= max_k:
            m = min_k + (max_k - min_k) // 2
            m_h = sum([ceil(pile / m) for pile in piles])
            if m_h > h:         # slow = always reject
                min_k = m + 1
            else:               # fast = inconclusive
                max_k = m - 1

        return min_k
