import itertools
import pathlib
import re
import unittest

class SearchProperties(unittest.TestCase):
    def test_membership_on_small_lists(self):
        readme = (pathlib.Path(__file__).resolve().parents[1] / "README.md").read_text()
        code = re.search(r"```python\n(.*?)```", readme, re.S).group(1)
        import ast
        tree = ast.parse(code)
        functions = ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef)], type_ignores=[])
        scope = {}
        exec(compile(functions, "<README>", "exec"), scope)
        for length in range(5):
            for values in itertools.product(range(-1, 2), repeat=length):
                for target in range(-2, 3):
                    for name in ("linear_search", "binary_search"):
                        self.assertEqual(scope[name](list(values), target), target in values)

if __name__ == "__main__":
    unittest.main()
