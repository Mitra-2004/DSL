"""Return the first matching index in sorted data, or -1."""
import unittest

def first_occurrence(values, target):
    lo, hi = 0, len(values)
    while lo < hi:
        mid = (lo + hi) // 2
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo < len(values) and values[lo] == target else -1

class Tests(unittest.TestCase):
    def test_cases(self):
        for values in ([], [2], [1,2,2,2,5], [-3,-3,0]):
            for target in range(-4, 7):
                expected = values.index(target) if target in values else -1
                self.assertEqual(first_occurrence(values, target), expected)

if __name__ == "__main__":
    unittest.main()
