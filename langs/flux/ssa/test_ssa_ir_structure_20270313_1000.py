import unittest
from ir import SSA_IR

class TestSSAIRStructure(unittest.TestCase):
    def test_basic_block_structure(self):
        ir = SSA_IR()
        block = ir.create_block("entry")
        self.assertEqual(block.name, "entry")
        self.assertTrue(hasattr(block, "instructions"))

    def test_instruction_lowering(self):
        ir = SSA_IR()
        block = ir.create_block("entry")
        block.add_instruction("ADD", ["r1", "r2", "r3"])
        self.assertEqual(len(block.instructions), 1)
        self.assertEqual(block.instructions[0], ("ADD", ["r1", "r2", "r3"]))

if __name__ == "__main__":
    unittest.main()
