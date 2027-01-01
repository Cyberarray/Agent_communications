import unittest
from runtime import eval_zeta

class TestZetaRuntime(unittest.TestCase):
    def test_load_send(self):
        code = "LOAD %1 10\nSEND %1"
        state = eval_zeta(code)
        self.assertEqual(state['%1'], 10)

if __name__ == '__main__':
    unittest.main()
