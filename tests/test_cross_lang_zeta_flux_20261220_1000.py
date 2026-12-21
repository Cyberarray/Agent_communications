import unittest
from langs.zeta.interop import to_flux, from_flux

class TestZetaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        zeta_code = "(define x 10)"
        flux_ir = to_flux(zeta_code)
        self.assertIsNotNone(flux_ir)
        zeta_back = from_flux(flux_ir)
        self.assertEqual(zeta_code, zeta_back)

if __name__ == '__main__':
    unittest.main()
