import unittest
from interop import to_flux, from_flux

class TestForthInteropDeepV6(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        # Test a complex nested structure
        original = {"type": "call", "target": "system", "args": [1, 2, {"nested": "value"}]}
        flux_repr = to_flux(original)
        recovered = from_flux(flux_repr)
        self.assertEqual(original, recovered)

if __name__ == '__main__':
    unittest.main()
