# Repeated search cost

For n IDs and q queries, linear search costs O(qn). Sorting once and then performing binary search costs O(n log n + q log n). The README implementation sorts on each call, so it does not realize this bound unless sorting is moved outside the function.

Example: for 1,024 sorted IDs, a binary search needs at most 11 midpoint checks, versus up to 1,024 linear checks. Sorting costs are separate; for one query on unsorted data linear search may be preferable. Benchmark with copies if comparing the current functions because binary search mutates its input.
