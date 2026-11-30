# Repeated customer ID lookup

For q lookups, scanning n IDs costs O(qn). Sorting a copy once and using binary search costs O(n log n + q log n); the README function instead sorts on each call. For membership-only queries, a set trades O(n) space for expected constant-time lookups. Preserve the original list when its order matters.
