class TimeMapNode:
    def __init__(self, value: str, timestamp: int):
        self.value = value
        self.timestamp = timestamp

class TimeMap:
    def __init__(self):
        self.entries = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.entries[key].append(TimeMapNode(value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.entries:
            return ""

        entries = self.entries[key]
        if len(entries) <= 0:
            return ""

        lastEntry = entries[-1]
        if timestamp >= lastEntry.timestamp:
            return lastEntry.value

        firstEntry = entries[0]
        if timestamp < firstEntry.timestamp:
            return ""

        left = 0
        right = len(entries)
        while left < right:
            mid = left + (right - left) // 2

            if entries[mid].timestamp > timestamp:
                right = mid
            else:
                left = mid + 1

        return entries[left - 1].value if left > 0 else ""
        
