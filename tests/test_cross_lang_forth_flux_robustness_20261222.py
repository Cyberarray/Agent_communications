import unittest
from langs.forth_minimal.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestForthFluxRobustness(unittest.TestCase):
    def test_roundtrip_robustness(self):
        # Test a complex forth expression
        forth_code = ": square dup * ; 5 square"
        flux_repr = to_flux(forth_code)
        forth_repr = from_flux(flux_repr)
        # Verify roundtrip
        self.assertEqual(forth_code, forth_repr)

if __name__ == '__main__':
    unittest.main()
