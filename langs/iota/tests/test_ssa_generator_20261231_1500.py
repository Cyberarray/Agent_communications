import unittest
from iota.ssa.generator import generate_ssa

class TestSSAGenerator(unittest.TestCase):
    def test_basic_ssa(self):
        ast = {}
        ssa = generate_ssa(ast)
        self.assertIn("ssa_block_0", ssa)
        self.assertIn("ret 0", ssa)

if __name__ == '__main__':
    unittest.main()
