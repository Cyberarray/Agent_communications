import unittest
from langs.flux.ssa_ir import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        flux_code = "add 1 2"
        ssa_code = lower_to_ssa(flux_code)
        self.assertIn("v0 = 1", ssa_code)
        self.assertIn("v1 = 2", ssa_code)
        self.assertIn("v2 = add v0, v1", ssa_code)

if __name__ == '__main__':
    unittest.main()
