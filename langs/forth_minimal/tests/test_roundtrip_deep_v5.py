import unittest
from interop import to_flux, from_flux

class TestForthDeepRoundTrip(unittest.TestCase):
    def test_complex_structure(self):
        # Test deep nested structure roundtrip
        original = {"type": "op", "value": "add", "args": [1, 2, {"type": "const", "value": 3}]}
        flux_repr = to_flux(original)
        recovered = from_flux(flux_repr)
        self.assertEqual(original, recovered)

if __name__ == '__main__':
    unittest.main()
