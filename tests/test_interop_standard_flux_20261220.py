import unittest
from langs.flux.interop_standard import FluxInteropStandard

class TestFluxInteropStandard(unittest.TestCase):
    def test_standard_compliance(self):
        standard = FluxInteropStandard()
        self.assertTrue(hasattr(standard, 'serialize'))
        self.assertTrue(hasattr(standard, 'deserialize'))

if __name__ == '__main__':
    unittest.main()
