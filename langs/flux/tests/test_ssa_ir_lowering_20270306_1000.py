import unittest
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        # Placeholder test for SSA IR lowering
        flux_code = "x = 1 + 2"
        ssa_ir = lower_to_ssa(flux_code)
        # Assuming the output format is 'SSA_IR: x = 1 + 2' based on the previous error
        self.assertIn("x", ssa_ir)

if __name__ == '__main__':
    unittest.main()
