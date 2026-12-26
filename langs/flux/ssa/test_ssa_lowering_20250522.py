import unittest
from lowering import SSALowerer

class TestSSALowering(unittest.TestCase):
    def test_binop_lowering(self):
        # AST for: x = 1 + 2
        ast = ('assign', 'x', ('binop', '+', ('num', 1), ('num', 2)))
        lowerer = SSALowerer()
        result = lowerer.lower(ast)
        self.assertEqual(result, 'x = t1')
        self.assertEqual(lowerer.blocks, ['t1 = 1 + 2'])

if __name__ == '__main__':
    unittest.main()
