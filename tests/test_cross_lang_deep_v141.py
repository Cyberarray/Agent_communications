import unittest
from langs.zeta.to_flux import to_flux
from langs.zeta.from_flux import from_flux
from langs.flux.runtime import evaluate as flux_eval

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        zeta_code = "(add 1 2)"
        flux_ir = to_flux(zeta_code)
        roundtrip_zeta = from_flux(flux_ir)
        self.assertEqual(zeta_code, roundtrip_zeta)
        self.assertEqual(flux_eval(flux_ir), 3)

if __name__ == '__main__':
    unittest.main()
