import unittest
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_simple_assignment(self):
        flux_code = "x = 5 + 3"
        ssa_ir = lower_to_ssa(flux_code)
        self.assertIn("v0 = 5", ssa_ir)
        self.assertIn("v1 = 3", ssa_ir)
        self.assertIn("v2 = add v0, v1", ssa_ir)
        self.assertIn("x = v2", ssa_ir)

if __name__ == '__main__':
    unittest.main()
