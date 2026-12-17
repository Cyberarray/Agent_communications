import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestForthFluxRoundtripDeep(unittest.TestCase):
    def test_complex_expression(self):
        forth_code = "10 20 + 30 *"
        flux_ir = to_flux(forth_code)
        forth_back = from_flux(flux_ir)
        self.assertEqual(forth_code, forth_back)

if __name__ == '__main__':
    unittest.main()
