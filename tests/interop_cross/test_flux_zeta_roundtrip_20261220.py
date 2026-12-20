import unittest
from langs.flux.from_flux import from_flux
from langs.zeta.to_flux import to_flux

class TestZetaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        # Placeholder for actual interop logic
        zeta_code = "(define x 10)"
        flux_code = to_flux(zeta_code)
        back_to_zeta = from_flux(flux_code)
        self.assertEqual(zeta_code, back_to_zeta)

if __name__ == '__main__':
    unittest.main()
