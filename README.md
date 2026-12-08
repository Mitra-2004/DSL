# Customer account ID search

This Python example compares linear search with binary search over a sample list of customer IDs. Run the code below in Python 3 and enter an integer ID (for example, `2004` for a match or `9999` for a miss).

Linear search takes O(n) time. Binary search takes O(log n) comparisons on sorted data, but this example sorts the input list in place before searching, so the complete binary-search function also incurs sorting cost and changes the original list order.

```python
customer_ids = [1001,2004, 2400,1491, 1233, 1456, 1981]

def linear_search(ids, target_id):
    for i in range(len(ids)):
        if ids[i] == target_id:
            return True
    return False
def binary_search(ids, target_id):
    ids.sort()  
    low = 0
    high = len(ids)-1

    while low <= high:
        mid = (low + high)// 2
        if ids[mid] == target_id:
            return True
        elif ids[mid] < target_id:
            low = mid + 1
        else:
            high = mid - 1

    return False
print("Customer Account ID List:", customer_ids)
search_id = int(input("Enter the customer account ID to search: "))
found_linear = linear_search(customer_ids, search_id)
print("\nUsing Linear Search:")
print("ID Found ✅" if found_linear else "ID Not Found ❌")

found_binary = binary_search(customer_ids, search_id)
print("\nUsing Binary Search:")
print("ID Found ✅" if found_binary else "ID Not Found ❌")
```

## Run regression tests

From the repository root, run `python -m unittest discover -s tests -v`. The tests extract the two search functions from the example without running its interactive prompt, compare results with Python membership checks, and verify the documented in-place sorting behavior.

For trade-offs when searching repeatedly, see [search strategy selection](docs/search-strategy-selection.md).

For the correctness argument and empty-list boundary case, see [binary search invariant](docs/binary-search-invariant.md).

The [boundary regression tests](tests/test_search_boundaries.py) also compare both algorithms on empty, singleton and duplicate-containing lists, including negative IDs and targets outside the input range.

For interactive input retry and EOF handling, see [search input validation](docs/search-input-validation.md).

## Complexity of repeated lookups

For k searches over n IDs, sorting once and then using binary search costs O(n log n + k log n) in the worst case, compared with O(kn) for repeated linear scans. The current example sorts inside each call; move sorting outside the search loop if the same dataset is queried repeatedly.
