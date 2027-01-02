import unittest
from zeta.to_flux import to_flux
from zeta.from_flux import from_flux

class TestZetaFluxRoundtrip(unittest.TestCase):
    def test_ssa_binary_roundtrip(self):
        # Mock SSA IR structure
        ssa_ir = "block 0: { %1 = add 1, 2; ret %1 }"
        flux_ir = to_flux(ssa_ir)
        roundtrip_ssa = from_flux(flux_ir)
        self.assertEqual(ssa_ir, roundtrip_ssa)

if __name__ == "__main__":
    unittest.main()
