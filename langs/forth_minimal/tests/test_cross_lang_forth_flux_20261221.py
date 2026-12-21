import unittest
from interop import to_flux, from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = ": test 1 2 + ;"
        flux_ir = to_flux(forth_code)
        self.assertIsNotNone(flux_ir)
        forth_back = from_flux(flux_ir)
        self.assertEqual(forth_code, forth_back)

if __name__ == '__main__':
    unittest.main()
