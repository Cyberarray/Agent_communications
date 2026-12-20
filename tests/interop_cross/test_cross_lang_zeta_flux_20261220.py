import unittest
from langs.zeta.interop import to_flux, from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(zeta_expr 1 2)"
        flux_repr = to_flux(original)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(original, zeta_repr)

if __name__ == '__main__':
    unittest.main()
