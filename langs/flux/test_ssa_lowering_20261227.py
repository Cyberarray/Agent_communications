import unittest
from ssa.ssa_ir import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        flux_code = "add 1 2"
        ssa_ir = lower_to_ssa(flux_code)
        self.assertIn("v0 = add 1, 2", ssa_ir)

if __name__ == "__main__":
    unittest.main()
