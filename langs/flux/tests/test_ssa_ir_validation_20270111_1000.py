import unittest
from langs.flux.ssa_ir import validate_ir

class TestSSAIRValidation(unittest.TestCase):
    def test_basic_ssa_block(self):
        # Minimal valid SSA block structure
        ir_code = """
        block 0:
            %1 = add 1, 2
            ret %1
        """
        self.assertTrue(validate_ir.validate(ir_code))

    def test_invalid_ssa_block(self):
        # Invalid SSA block structure
        ir_code = """
        block 0:
            %1 = add 1
            ret %1
        """
        with self.assertRaises(ValueError):
            validate_ir.validate(ir_code)

if __name__ == '__main__':
    unittest.main()
