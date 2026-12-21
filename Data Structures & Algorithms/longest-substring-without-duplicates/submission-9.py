class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        l, r = 0, 0     # pointers of sliding window
        n = len(s)

        # edge-case
        if len(s) == 1 or len(s) == 0: return len(s)

        seen = []

        while r < n:
            if s[r] in seen:
                longest = max(longest, r - l)
                i = 0   # for indexing in seen
                while seen[i] != s[r]:
                    i += 1
                del seen[0:i + 1]
                l += i + 1
            seen.append(s[r])
            r += 1

        return max(longest, r - l)
            