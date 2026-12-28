import unittest
from langs.flux.ssa.lowering import lower_to_ssa
from langs.flux.ssa.ir import validate_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        # Mock flux AST node
        flux_ast = {"type": "assign", "target": "x", "value": 10}
        ssa_ir = lower_to_ssa(flux_ast)
        self.assertTrue(validate_ssa(ssa_ir))

if __name__ == "__main__":
    unittest.main()
