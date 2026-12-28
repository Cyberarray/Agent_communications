import unittest
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        flux_code = "x = 1 + 2"
        ssa_ir = lower_to_ssa(flux_code)
        self.assertIn("v0 = const 1", ssa_ir)
        self.assertIn("v1 = const 2", ssa_ir)
        self.assertIn("v2 = add v0, v1", ssa_ir)

if __name__ == "__main__":
    unittest.main()
