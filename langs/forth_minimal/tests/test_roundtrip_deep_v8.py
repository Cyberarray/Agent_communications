import unittest
from interop import to_flux, from_flux

class TestForthRoundtripDeepV8(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        # Test a more complex structure to ensure interop robustness
        original = {"type": "call", "name": "add", "args": [10, 20]}
        flux_repr = to_flux(original)
        forth_repr = from_flux(flux_repr)
        self.assertEqual(original, forth_repr)

if __name__ == '__main__':
    unittest.main()
