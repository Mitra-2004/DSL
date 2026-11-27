# Binary search invariant

On sorted input, if a target exists and has not yet been found, at least one matching index lies between low and high inclusive. Initially this covers the entire list. If the midpoint is less than the target, all indices at or below it can be discarded; if greater, discard indices at or above it. Each unsuccessful iteration reduces the interval. When low exceeds high, no candidate remains.

Trace the sorted sample from the README for target 2004: midpoint 1491, then 2004. For target 9999, each comparison discards the lower half until the interval is empty. The sort step is necessary for the invariant and is separate from the search itself.
