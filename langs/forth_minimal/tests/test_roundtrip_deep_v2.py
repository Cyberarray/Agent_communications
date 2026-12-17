import unittest
from interop import to_flux, from_flux

class TestForthFluxRoundtripDeep(unittest.TestCase):
    def test_complex_expression_roundtrip(self):
        forth_code = ": square dup * ; 5 square"
        flux_ir = to_flux(forth_code)
        forth_back = from_flux(flux_ir)
        # Verify roundtrip consistency
        self.assertEqual(to_flux(forth_back), flux_ir)

if __name__ == '__main__':
    unittest.main()
