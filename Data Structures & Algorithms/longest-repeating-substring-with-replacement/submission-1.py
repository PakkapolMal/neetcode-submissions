from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """ 
        s[l]..[r] is the range for searching longest string
        it has k times maximum to fail
        """
        n = len(s)
        if n <= 1: return n

        longest = 0
        l, r = 0, 0
        count = defaultdict(int)

        while r < n:
            count[s[r]] += 1
            while (r - l + 1) - max(count.values()) > k:    # invalid
                count[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)
            r += 1
        
        return longest
