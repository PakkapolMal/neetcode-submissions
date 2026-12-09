from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        stack = deque()
        s_dict = {'(': ')', '{': '}', '[': ']'}
        for c in s:
            if c in s_dict:
                stack.append(c)
            else:
                if not stack:
                    return False
                if s_dict.get(stack.pop()) != c:
                    return False
        if len(stack) != 0:
            return False
        return True
