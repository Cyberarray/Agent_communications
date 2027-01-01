import unittest
from flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        code = "x = 1 + 2"
        ssa = lower_to_ssa(code)
        self.assertIn("v0", ssa)
        self.assertIn("add", ssa)

if __name__ == '__main__':
    unittest.main()
