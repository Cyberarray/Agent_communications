import unittest
from interop import to_flux, from_flux

class TestForthDeepRoundtrip(unittest.TestCase):
    def test_complex_roundtrip(self):
        original = "10 20 + 30 *"
        flux_repr = to_flux(original)
        forth_repr = from_flux(flux_repr)
        self.assertEqual(original, forth_repr)

if __name__ == '__main__':
    unittest.main()
