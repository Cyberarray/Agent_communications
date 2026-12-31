import unittest
from zeta.to_flux import to_flux
from zeta.from_flux import from_flux

class TestSSALowering(unittest.TestCase):
    def test_ssa_roundtrip(self):
        # Minimal SSA IR representation
        ssa_code = "block 0: add r1, r2, r3"
        flux_code = to_flux(ssa_code)
        self.assertIsNotNone(flux_code)
        recovered = from_flux(flux_code)
        self.assertEqual(ssa_code, recovered)

if __name__ == '__main__':
    unittest.main()
