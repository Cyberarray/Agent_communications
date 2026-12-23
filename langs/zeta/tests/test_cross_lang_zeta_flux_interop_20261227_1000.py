import unittest
from langs.zeta.to_flux import to_flux
from langs.zeta.from_flux import from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        zeta_code = "zeta_expr_1"
        flux_code = to_flux(zeta_code)
        zeta_back = from_flux(flux_code)
        self.assertEqual(zeta_code, zeta_back)

if __name__ == '__main__':
    unittest.main()
