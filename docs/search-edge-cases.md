# Search edge cases

Use the README functions with independent copies of each input because binary_search sorts its argument in place.

| IDs | Target | Expected |
|---|---|---|
| [] | 1 | False |
| [5] | 5 | True |
| [5] | 4 | False |
| [8, 2, 8] | 8 | True |
| [9, 1, 4] | 1 | True |
| [9, 1, 4] | 10 | False |

These are proposed manual cases, not a recorded test run.
