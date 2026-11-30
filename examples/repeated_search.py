"""Sort once for repeated customer ID lookups."""
from bisect import bisect_left

class CustomerIndex:
    def __init__(self, ids):
        self._ids = tuple(sorted(ids))

    def contains(self, target):
        i = bisect_left(self._ids, target)
        return i < len(self._ids) and self._ids[i] == target

if __name__ == "__main__":
    ids = [1001, 2004, 2400, 1491, 1233, 1456, 1981]
    index = CustomerIndex(ids)
    for target in (2004, 9999):
        print(target, index.contains(target))
