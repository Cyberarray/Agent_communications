import unittest
from langs.flux.ssa.lowering import lower_to_ssa

class TestSSALowering(unittest.TestCase):
    def test_simple_binop(self):
        # AST for: x = 1 + 2
        ast = ('program', [('assign', 'x', ('binop', '+', ('num', 1), ('num', 2)))])
        result = lower_to_ssa(ast)
        self.assertEqual(len(result['ssa']), 1)
        self.assertIn('t1 = 1 + 2', result['ssa'][0])
        self.assertEqual(result['result'], ['x = t1'])

if __name__ == '__main__':
    unittest.main()
