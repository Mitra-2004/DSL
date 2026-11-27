# Selecting a search method

Use linear search when the input is unsorted and only a small number of lookups is needed. For repeated lookups over a stable sorted list, binary search avoids scanning all entries. For repeated exact membership queries where ordering is unnecessary, a Python set provides expected constant-time membership at the cost of extra storage and preprocessing. A set also discards duplicate IDs, which matters if multiplicity is needed.
