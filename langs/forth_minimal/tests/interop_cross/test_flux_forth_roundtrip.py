import unittest
from interop import to_flux, from_flux

class TestForthFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = "1 2 + ."
        flux_rep = to_flux(forth_code)
        forth_back = from_flux(flux_rep)
        self.assertEqual(forth_code, forth_back)

if __name__ == '__main__':
    unittest.main()
