# Repeated customer ID lookup

For q lookups, scanning n IDs costs O(qn). Sorting a copy once and using binary search costs O(n log n + q log n); the README function instead sorts on each call. For membership-only queries, a set trades O(n) space for expected constant-time lookups. Preserve the original list when its order matters.

## Practical break-even example

For 1,024 IDs and 100 unsuccessful queries, a linear scan performs 102,400 equality checks. Binary search on an already sorted list requires at most 11 iterations per lookup, or 1,100 iterations across the queries, excluding preprocessing. These are theoretical counts, not measured timings; sorting costs and Python overhead affect actual performance.
