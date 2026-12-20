from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.times = defaultdict(list)
        # times structure: {key: [timestamp, value]}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.times[key].append([timestamp, value])        
        

    def get(self, key: str, timestamp: int) -> str:
        items = self.times.get(key)
        # timestamp out of range
        if not items or items[0][0] > timestamp:
            return ""
        l, r = 0, len(items) - 1
        
        while l <= r:
            m = (l + r) // 2
            m_time = items[m][0]    # timestamp at index m
            if m_time == timestamp:
                return items[m][1]  # value at index m
            elif m_time < timestamp:
                l = m + 1
            else:
                r = m - 1

        return items[l - 1][1]

