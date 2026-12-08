"""Compare repeated membership queries with and without presorting."""
from bisect import bisect_left
from random import Random
from time import perf_counter


def main():
    rng = Random(42)
    ids = rng.sample(range(100_000), 10_000)
    queries = [rng.randrange(100_000) for _ in range(500)]
    start = perf_counter()
    linear = [q in ids for q in queries]
    linear_time = perf_counter() - start
    start = perf_counter()
    ordered = sorted(ids)
    binary = []
    for q in queries:
        i = bisect_left(ordered, q)
        binary.append(i < len(ordered) and ordered[i] == q)
    binary_time = perf_counter() - start
    if linear != binary:
        raise AssertionError('Search results differ')
    print(f'Linear: {linear_time:.6f}s; sort + binary: {binary_time:.6f}s')


if __name__ == '__main__':
    main()
