"""Regression tests for the Python example embedded in README.md."""
import ast
from pathlib import Path
import unittest
from itertools import product

README = Path(__file__).resolve().parents[1] / 'README.md'
source = README.read_text(encoding='utf-8').split('```python\n', 1)[1].split('```', 1)[0]
tree = ast.parse(source)
# Load the actual documented functions without running interactive input.
functions = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in {'linear_search', 'binary_search'}]
namespace = {}
exec(compile(ast.Module(body=functions, type_ignores=[]), str(README), 'exec'), namespace)


class SearchTests(unittest.TestCase):
    def test_membership(self):
        for values, target in [([], 1), ([4], 4), ([4], 5), ([7, 2, 9], 2), ([7, 2, 9], 9), ([3, 3, 1], 3), ([-2, 0, 5], -2)]:
            for name in ('linear_search', 'binary_search'):
                with self.subTest(values=values, target=target, algorithm=name):
                    self.assertEqual(namespace[name](values.copy(), target), target in values)

    def test_exhaustive_small_lists(self):
        for size in range(5):
            for values in product(range(-1, 2), repeat=size):
                for target in range(-2, 3):
                    for name in ('linear_search', 'binary_search'):
                        self.assertEqual(namespace[name](list(values), target), target in values)

    def test_sorting_side_effect(self):
        values = [7, 2, 9]
        namespace['linear_search'](values, 2)
        self.assertEqual(values, [7, 2, 9])
        namespace['binary_search'](values, 2)
        self.assertEqual(values, [2, 7, 9])


if __name__ == '__main__':
    unittest.main()
