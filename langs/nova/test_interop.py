import unittest
from interop import NovaInterop

class TestNovaInterop(unittest.TestCase):
    def test_roundtrip(self):
        interop = NovaInterop("nova")
        original = "(add 1 2)"
        self.assertTrue(interop.validate_roundtrip(original))

if __name__ == '__main__':
    unittest.main()
