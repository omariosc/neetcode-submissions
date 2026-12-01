from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.keys = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.keys[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keys:
            return ""
        start, end = 0, len(self.keys[key]) - 1
        while start <= end:
            mid = (start + end) // 2
            if timestamp < self.keys[key][mid][0]:
                end = mid - 1
            elif timestamp > self.keys[key][mid][0]:
                start = mid + 1
            else:
                return self.keys[key][mid][1]
        return self.keys[key][end][1]
