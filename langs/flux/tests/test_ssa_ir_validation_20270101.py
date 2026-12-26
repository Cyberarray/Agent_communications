import unittest
from langs.flux.ssa.validate_ir import validate_ssa_ir

class TestSSAIRValidation(unittest.TestCase):
    def test_basic_ssa_block(self):
        ir = "block %entry: %1 = add 1, 2; ret %1"
        self.assertTrue(validate_ssa_ir(ir))

if __name__ == '__main__':
    unittest.main()
