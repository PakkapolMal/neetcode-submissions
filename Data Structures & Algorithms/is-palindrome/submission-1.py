class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s = ''.join(ch for ch in s if ch.isalnum())
        clean_s = clean_s.lower()
        l, r = 0, len(clean_s) - 1
        while l <= r:
            if clean_s[l] != clean_s[r]:
                return False
            l += 1
            r -= 1
        return True