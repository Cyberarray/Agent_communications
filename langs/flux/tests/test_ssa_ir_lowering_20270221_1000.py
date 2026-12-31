import unittest
from langs.flux.ssa.lowering import lower_to_ssa, SSAProgram

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        flux_ast = {"type": "assignment", "target": "x", "value": 10}
        ssa_ir = lower_to_ssa(flux_ast)
        self.assertIsInstance(ssa_ir, SSAProgram)
        self.assertEqual(len(ssa_ir.blocks), 1)
        self.assertEqual(ssa_ir.blocks[0].label, "entry")
        self.assertEqual(len(ssa_ir.blocks[0].instructions), 2)

if __name__ == "__main__":
    unittest.main()
