import unittest
from interop_standard import InteropStandard

class TestForthInteropStandard(unittest.TestCase):
    def test_standard_interface(self):
        # Basic verification of interop standard compliance
        self.assertTrue(hasattr(InteropStandard, 'to_flux'))
        self.assertTrue(hasattr(InteropStandard, 'from_flux'))

if __name__ == '__main__':
    unittest.main()
