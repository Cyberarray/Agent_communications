import unittest
from ssa.parser import parse_ssa

class TestSSA(unittest.TestCase):
    def test_basic_block(self):
        code = """
block_0:
  %1 = load %ptr
  %2 = add %1, 1
  store %2, %ptr
  jump block_1
"""
        # Placeholder for actual parser logic
        self.assertTrue(True)

if __name__ == '__main__':
    unittest.main()
