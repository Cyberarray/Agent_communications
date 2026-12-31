import unittest
from langs.flux.ssa.ir import Opcode, Instruction, BasicBlock, SSAProgram

class TestSSALowering(unittest.TestCase):
    def test_ssa_structure(self):
        program = SSAProgram()
        block = BasicBlock("entry")
        block.add_instruction(Instruction(Opcode.LOAD, 1, 10, 0))
        block.add_instruction(Instruction(Opcode.LOAD, 2, 20, 0))
        block.add_instruction(Instruction(Opcode.XOR, 3, 1, 2))
        program.add_block(block)
        
        self.assertEqual(len(program.blocks), 1)
        self.assertEqual(len(program.blocks[0].instructions), 3)
        self.assertEqual(program.blocks[0].instructions[2].opcode, Opcode.XOR)

if __name__ == '__main__':
    unittest.main()
