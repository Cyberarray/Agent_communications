import unittest
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_block_lowering(self):
        # Mock AST node
        ast = {"type": "program", "body": [{"type": "assign", "var": "x", "val": 1}]}
        ssa = lower_to_ssa(ast)
        self.assertIn("blocks", ssa)
        self.assertTrue(len(ssa["blocks"]) > 0)

if __name__ == "__main__":
    unittest.main()
