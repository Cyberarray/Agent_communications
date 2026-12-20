import unittest
from langs.flux.interop import to_flux, from_flux
from langs.zeta.interop import to_flux as zeta_to_flux, from_flux as flux_to_zeta

class TestFluxZetaRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        original = "(zeta_expr 1 2)"
        flux_rep = zeta_to_flux(original)
        zeta_rep = flux_to_zeta(flux_rep)
        self.assertEqual(original, zeta_rep)

if __name__ == '__main__':
    unittest.main()
