import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestZetaRoundtripComplex(unittest.TestCase):
    def test_complex_roundtrip(self):
        # Complex nested structure
        original = "(zeta_expr (a 1) (b (c 2)))"
        flux_repr = to_flux(original)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(original, zeta_repr)

if __name__ == '__main__':
    unittest.main()
