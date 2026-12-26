import unittest
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSAIRLowering(unittest.TestCase):
    def test_basic_lowering(self):
        # Placeholder test for SSA IR lowering
        code = "x = 1 + 2"
        ssa = lower_to_ssa(code)
        self.assertIn("x", ssa)
        self.assertIn("1", ssa)
        self.assertIn("2", ssa)

if __name__ == "__main__":
    unittest.main()
