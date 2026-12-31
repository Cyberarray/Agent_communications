import unittest
import sys
import os

# Ensure the root directory is in sys.path
sys.path.append(os.getcwd())

from langs.flux.ssa.lowering import SSAProgram, BasicBlock, lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_basic_lowering(self):
        prog = lower_to_ssa(None)
        self.assertEqual(len(prog.blocks), 1)
        self.assertEqual(prog.blocks[0].label, "entry")
        self.assertEqual(len(prog.blocks[0].instructions), 2)
        self.assertEqual(prog.blocks[0].instructions[0].op, "add")
        self.assertEqual(prog.blocks[0].instructions[0].result, "t0")

if __name__ == "__main__":
    unittest.main()
