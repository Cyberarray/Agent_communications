import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        # Minimal test case for SSA lowering
        flux_code = "x = 1 + 2"
        ssa_ir = lower_to_ssa(flux_code)
        self.assertIsNotNone(ssa_ir)

if __name__ == '__main__':
    unittest.main()
