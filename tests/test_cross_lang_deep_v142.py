import unittest
from langs.zeta.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_zeta, from_flux as flux_from_zeta

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(zeta_expr :data 42)"
        flux_repr = to_flux(original)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(original, zeta_repr)

if __name__ == '__main__':
    unittest.main()
