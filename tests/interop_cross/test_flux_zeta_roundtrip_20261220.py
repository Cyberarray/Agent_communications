import unittest
from langs.zeta.to_flux import to_flux
from langs.zeta.from_flux import from_flux

class TestZetaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        original = "(zeta_expr 1 2 3)"
        flux_rep = to_flux(original)
        zeta_rep = from_flux(flux_rep)
        self.assertEqual(original, zeta_rep)

if __name__ == '__main__':
    unittest.main()
