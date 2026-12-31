import unittest
from iota.ssa.generator import generate_ssa

class TestSSA(unittest.TestCase):
    def test_ssa_generation(self):
        code = "def add(a, b) { return a + b }"
        ssa = generate_ssa(code)
        self.assertIn("block", ssa)
        self.assertIn("add", ssa)

if __name__ == '__main__':
    unittest.main()
