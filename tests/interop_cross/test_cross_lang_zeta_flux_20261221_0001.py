import unittest
from langs.zeta.to_flux import to_flux
from langs.flux.from_flux import from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        zeta_code = "(define x 10)"
        flux_code = to_flux(zeta_code)
        result = from_flux(flux_code)
        self.assertEqual(zeta_code, result)

if __name__ == '__main__':
    unittest.main()
