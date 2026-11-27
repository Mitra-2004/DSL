# Search cost worksheet

The README's binary search sorts the input list in place on every call. For repeated queries, a separate sorted copy can be prepared once, then searched without changing the caller's list.

For n records and q queries, linear search costs O(qn) in the worst case. Sorting once and using binary search costs O(n log n + q log n) in the worst case, with O(n) extra storage if the original list is retained separately. Sorting on every call instead costs O(q n log n) in the general worst case.

Edge cases to consider: empty list, one element, duplicate IDs, missing target below the minimum, missing target above the maximum. The current Boolean return value does not specify which duplicate index was found. These are analysis notes, not a claim that the implementation has been changed.
