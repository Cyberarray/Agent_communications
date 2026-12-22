import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.forth_minimal.from_flux import from_flux

class TestForthFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        original = "1 2 + ."
        flux_repr = to_flux(original)
        forth_repr = from_flux(flux_repr)
        self.assertEqual(original, forth_repr)

if __name__ == '__main__':
    unittest.main()
