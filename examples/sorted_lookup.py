"""Prepare a sorted copy once for repeated membership queries."""
from bisect import bisect_left


def prepare(ids):
    return sorted(ids)


def contains(sorted_ids, target):
    index = bisect_left(sorted_ids, target)
    return index < len(sorted_ids) and sorted_ids[index] == target


if __name__ == "__main__":
    original = [2004, 1001, 2004, -1]
    index = prepare(original)
    assert original == [2004, 1001, 2004, -1]
    assert contains(index, 2004)
    assert not contains(index, 9999)
    assert not contains([], 0)
    assert contains(index, -1)
