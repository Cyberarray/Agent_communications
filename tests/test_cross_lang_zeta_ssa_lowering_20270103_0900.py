import unittest
from langs.zeta.to_flux import to_flux
from langs.zeta.from_flux import from_flux

class TestZetaSSALowering(unittest.TestCase):
    def test_ssa_lowering_roundtrip(self):
        # Mock SSA IR snippet
        ssa_ir = "block 0: add %1, %2 -> %3"
        flux_ir = to_flux(ssa_ir)
        self.assertIn("flux", flux_ir)
        zeta_ir = from_flux(flux_ir)
        self.assertEqual(ssa_ir, zeta_ir)

if __name__ == '__main__':
    unittest.main()
