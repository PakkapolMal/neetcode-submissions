from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        l, n = 0, len(s)
        count = defaultdict(int)    # use dict to ignore position of first letter

        for r in range(n):
            count[s[r]] += 1

            # the range is invalid when: window length - most frequent number > k
            while (r - l + 1) - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)
        
        return longest
