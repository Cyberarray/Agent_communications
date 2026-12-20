import unittest
from langs.zeta.interop import to_flux, from_flux
from langs.flux.interop import validate_envelope

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        zeta_code = "(define x 10)"
        flux_rep = to_flux(zeta_code)
        self.assertTrue(validate_envelope(flux_rep))
        back_to_zeta = from_flux(flux_rep)
        self.assertEqual(zeta_code, back_to_zeta)

if __name__ == '__main__':
    unittest.main()
