import unittest
from langs.zeta.to_flux import to_flux
from langs.zeta.from_flux import from_flux

class TestZetaFluxSSA(unittest.TestCase):
    def test_roundtrip_ssa_lowering(self):
        zeta_code = "ssa_block_0: add r1, r2, r3"
        flux_code = to_flux(zeta_code)
        self.assertIn("flux", flux_code)
        back_to_zeta = from_flux(flux_code)
        self.assertEqual(zeta_code, back_to_zeta)

if __name__ == "__main__":
    unittest.main()
