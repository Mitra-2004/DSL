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
