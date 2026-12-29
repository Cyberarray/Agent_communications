import unittest
from .parser import SSAParser

class TestParser(unittest.TestCase):
    def test_parser(self):
        code = "ADD r1 r2 r3"
        parser = SSAParser(code)
        ast = parser.parse()
        self.assertEqual(ast["type"], "program")

if __name__ == '__main__':
    unittest.main()
