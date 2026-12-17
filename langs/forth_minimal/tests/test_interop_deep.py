import unittest
from interop import to_flux, from_flux

class TestForthInteropDeep(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        # Test a complex structure roundtrip
        original = {"type": "op", "value": "add", "args": [1, 2]}
        flux_repr = to_flux(original)
        recovered = from_flux(flux_repr)
        self.assertEqual(original, recovered)

if __name__ == '__main__':
    unittest.main()
