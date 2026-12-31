import unittest
import sys
import os
sys.path.append(os.getcwd())
from langs.flux.ssa_ir import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        code = "add 1 2"
        ssa = lower_to_ssa(code)
        self.assertIn("v0", ssa)
        self.assertIn("add", ssa)

if __name__ == '__main__':
    unittest.main()
