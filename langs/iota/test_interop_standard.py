import unittest
from interop_standard import InteropStandard

class TestIotaInteropStandard(unittest.TestCase):
    def test_standard_interface(self):
        # Verify iota implements the required interop methods
        self.assertTrue(hasattr(InteropStandard, 'serialize'))
        self.assertTrue(hasattr(InteropStandard, 'deserialize'))
        self.assertTrue(hasattr(InteropStandard, 'to_flux'))
        self.assertTrue(hasattr(InteropStandard, 'from_flux'))

if __name__ == '__main__':
    unittest.main()
