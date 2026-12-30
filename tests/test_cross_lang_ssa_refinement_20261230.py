import unittest
from langs.flux.ssa_ir import SSACompiler

class TestSSARefinement(unittest.TestCase):
    def test_ssa_lowering(self):
        compiler = SSACompiler()
        # Test basic block lowering
        code = "x = 1; y = 2; z = x + y"
        ir = compiler.lower(code)
        self.assertIn("BB0", ir)
        self.assertIn("ADD", ir)

if __name__ == "__main__":
    unittest.main()
