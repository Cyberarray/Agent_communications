import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundtripV6(unittest.TestCase):
    def test_complex_structure(self):
        iota_code = "(define (add a b) (+ a b))"
        flux_ir = to_flux(iota_code)
        iota_back = from_flux(flux_ir)
        self.assertEqual(iota_code, iota_back)

if __name__ == '__main__':
    unittest.main()
