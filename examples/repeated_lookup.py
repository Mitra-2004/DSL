"""Sort once for repeated membership queries without mutating input."""
from bisect import bisect_left
import unittest

class CustomerIndex:
    def __init__(self, ids):
        self._ids = sorted(ids)

    def contains(self, target):
        i = bisect_left(self._ids, target)
        return i < len(self._ids) and self._ids[i] == target

class IndexTests(unittest.TestCase):
    def test_duplicates_and_boundaries(self):
        ids = [4, 1, 4]
        index = CustomerIndex(ids)
        self.assertEqual(ids, [4, 1, 4])
        for target in range(6):
            self.assertEqual(index.contains(target), target in ids)

    def test_empty(self):
        self.assertFalse(CustomerIndex([]).contains(0))

if __name__ == "__main__":
    unittest.main()
