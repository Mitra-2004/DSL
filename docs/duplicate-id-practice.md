# Duplicate ID search

With IDs `[4, 4, 7]`, searching for 4 returns True in both examples. Neither function promises an index or counts duplicates. To return the first occurrence in sorted data, continue searching the left half after a match or use `bisect_left` and check the returned index against the list length.
