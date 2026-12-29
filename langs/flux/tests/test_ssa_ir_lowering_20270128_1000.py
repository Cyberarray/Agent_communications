import unittest
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        code = "x = 1 + 2"
        ssa = lower_to_ssa(code)
        self.assertIn("v0 = 1", ssa)
        self.assertIn("v1 = 2", ssa)
        self.assertIn("v2 = add v0, v1", ssa)

if __name__ == "__main__":
    unittest.main()
