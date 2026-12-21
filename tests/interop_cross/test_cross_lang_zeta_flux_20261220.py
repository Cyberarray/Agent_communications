import unittest
from langs.zeta.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        zeta_code = "(define x 10)"
        flux_ir = to_flux(zeta_code)
        back_to_zeta = from_flux(flux_ir)
        self.assertEqual(zeta_code, back_to_zeta)

if __name__ == '__main__':
    unittest.main()
