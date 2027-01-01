import unittest
from langs.flux.ssa_ir import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        # Placeholder for actual lowering test
        code = "x = 1 + 2"
        ssa = lower_to_ssa(code)
        self.assertIn("v0", ssa)
        self.assertIn("add", ssa)

if __name__ == "__main__":
    unittest.main()
