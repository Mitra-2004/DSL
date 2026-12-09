import ast
import unittest
from pathlib import Path

def functions():
    readme = (Path(__file__).resolve().parents[1] / "README.md").read_text(encoding="utf-8")
    code = readme.split("```python", 1)[1].split("```", 1)[0]
    tree = ast.parse(code.strip())
    namespace = {}
    exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef)], type_ignores=[]), "<search example>", "exec"), namespace)
    return namespace

class SearchBoundaryTests(unittest.TestCase):
    def test_duplicates_and_extremes(self):
        f = functions()
        for values in ([], [4], [9, -2, 4, 4, 0]):
            for target in (-3, -2, 0, 4, 9, 10):
                for name in ("linear_search", "binary_search"):
                    with self.subTest(values=values, target=target, algorithm=name):
                        self.assertEqual(f[name](values.copy(), target), target in values)

    def test_input_order_contract(self):
        f = functions()
        values = [9, 1, 4, 1]
        original = values.copy()
        for target in (4, 100):
            with self.subTest(target=target):
                linear_values = original.copy()
                f["linear_search"](linear_values, target)
                self.assertEqual(linear_values, original)
                binary_values = original.copy()
                f["binary_search"](binary_values, target)
                self.assertEqual(binary_values, sorted(original))

    def test_small_sequences_exhaustively(self):
        from itertools import product
        f = functions()
        for size in range(5):
            for values in product(range(-1, 2), repeat=size):
                for target in range(-2, 3):
                    for name in ('linear_search', 'binary_search'):
                        with self.subTest(values=values, target=target, algorithm=name):
                            self.assertEqual(f[name](list(values), target), target in values)

    def test_sort_preserves_multiset(self):
        from collections import Counter
        f = functions()
        values = [3, -5, 3, 0, -5]
        original = Counter(values)
        f["binary_search"](values, 99)
        self.assertEqual(Counter(values), original)
        self.assertEqual(values, sorted(values))
