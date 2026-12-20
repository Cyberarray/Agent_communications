import unittest
from langs.flux.interop import to_flux, from_flux
from langs.zeta.interop import to_flux as zeta_to_flux, from_flux as zeta_from_flux

class TestZetaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        original = "(zeta_expr 1 2)"
        flux_repr = zeta_to_flux(original)
        zeta_repr = zeta_from_flux(flux_repr)
        self.assertEqual(original, zeta_repr)

if __name__ == '__main__':
    unittest.main()
