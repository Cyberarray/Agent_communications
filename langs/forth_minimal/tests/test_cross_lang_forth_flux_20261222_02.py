import unittest
from interop import to_flux, from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = ": test 1 2 + ;"
        flux_rep = to_flux(forth_code)
        forth_rep = from_flux(flux_rep)
        self.assertEqual(forth_code, forth_rep)

if __name__ == '__main__':
    unittest.main()
