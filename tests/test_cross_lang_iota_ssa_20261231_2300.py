import unittest
from iota.ssa.generator import generate_ssa

class TestIotaSSA(unittest.TestCase):
    def test_basic_ssa_lowering(self):
        code = "x = 1 + 2"
        ssa = generate_ssa(code)
        self.assertIn("v0 = 1", ssa)
        self.assertIn("v1 = 2", ssa)
        self.assertIn("v2 = add v0, v1", ssa)

if __name__ == '__main__':
    unittest.main()
