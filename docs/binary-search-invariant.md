# Binary search invariant

Once the IDs are sorted, if the target exists and has not been returned, it lies between low and high inclusive. Comparing the midpoint eliminates the half that cannot contain the target. Assigning mid + 1 or mid - 1 strictly shrinks the interval, ensuring termination. With duplicates, the documented Boolean search does not promise to identify the first occurrence.
