import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestZetaInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(zeta_expr 1 2)"
        flux_repr = to_flux(original)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(original, zeta_repr)

if __name__ == "__main__":
    unittest.main()
