import unittest
from interop import to_flux, from_flux

class TestForthFluxRoundtripV8(unittest.TestCase):
    def test_complex_expression(self):
        forth_code = "10 20 + 5 *"
        flux_ir = to_flux(forth_code)
        forth_back = from_flux(flux_ir)
        self.assertEqual(forth_code, forth_back)

if __name__ == '__main__':
    unittest.main()
