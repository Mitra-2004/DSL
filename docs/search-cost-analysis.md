# Repeated searches

The README implementation sorts the list in place on every binary_search call. A worst-case comparison model gives O(n log n) sorting plus O(log n) search per call; Python's adaptive sort can be faster on already sorted data.

For q searches over unchanged data, sorting once and then using a binary search that assumes sorted input costs O(n log n + q log n). Linear search costs O(qn). If only one lookup is needed, sorting solely to perform it may not be worthwhile.
