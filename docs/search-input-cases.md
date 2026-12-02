# Search input cases

| Input | Expected outcome |
|---|---|
| 2004 | Both searches find the ID |
| 1001 | Both find the smallest sample ID |
| 2400 | Both find the largest sample ID |
| 9999 | Neither finds a match |
| abc | `int()` raises ValueError before searching |

For a reusable command-line version, catch ValueError at the input boundary, report the invalid input, and leave the search functions responsible only for searching. These are expected cases, not executed results.
