from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        s_dict = {'(': ')', '{': '}', '[': ']'}
        for c in s:
            if c in s_dict:
                stack.append(c)
            else:
                try:
                    open_c = s_dict.get(stack.pop())
                except IndexError:
                    return False
                if open_c != c:
                    return False
        if len(stack) != 0:
            return False
        return True
