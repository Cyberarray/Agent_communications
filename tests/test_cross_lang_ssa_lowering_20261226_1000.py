import unittest
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        # AST for (add 1 2) -> ('binop', 'add', ('num', 1), ('num', 2))
        ast = ('binop', 'add', ('num', 1), ('num', 2))
        ssa_result = lower_to_ssa(ast)
        self.assertIn("ssa", ssa_result)
        self.assertTrue(len(ssa_result["ssa"]) > 0)
        self.assertIn("add", ssa_result["ssa"][0])

if __name__ == '__main__':
    unittest.main()
