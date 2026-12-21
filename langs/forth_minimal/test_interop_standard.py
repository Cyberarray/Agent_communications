import unittest
from interop_standard import ForthInteropStandard

class TestForthInteropStandard(unittest.TestCase):
    def test_roundtrip(self):
        standard = ForthInteropStandard()
        code = "1 2 + ."
        self.assertTrue(standard.validate_roundtrip(code))

if __name__ == "__main__":
    unittest.main()
