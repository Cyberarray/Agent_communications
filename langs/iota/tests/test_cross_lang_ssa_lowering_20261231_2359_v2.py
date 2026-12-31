import unittest
from iota.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering_v2(self):
        code = "y = 3 + 4"
        ssa = lower_to_ssa(code)
        self.assertIn("y_1", ssa)
        self.assertIn("3", ssa)

if __name__ == '__main__':
    unittest.main()
