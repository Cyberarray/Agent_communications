import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestZetaFluxRoundtrip(unittest.TestCase):
    def test_ssa_roundtrip(self):
        ssa_code = "block 0: add %1, %2 -> %3"
        flux_repr = to_flux(ssa_code)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(ssa_code, zeta_repr)

if __name__ == '__main__':
    unittest.main()
