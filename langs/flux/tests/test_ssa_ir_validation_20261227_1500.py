import unittest
import sys
import os
sys.path.append(os.getcwd())
from langs.flux.ssa.ir import SSAProgram, BasicBlock, BinaryOp

class TestSSA(unittest.TestCase):
    def test_ssa_structure(self):
        prog = SSAProgram()
        block = BasicBlock("entry")
        block.instructions.append(BinaryOp("v1", "add", "a", "b"))
        prog.blocks.append(block)
        
        self.assertEqual(len(prog.blocks[0].instructions), 1)
        instr = prog.blocks[0].instructions[0]
        self.assertEqual(instr.target, "v1")
        self.assertEqual(instr.op, "add")

if __name__ == "__main__":
    unittest.main()
