import unittest
from interop import to_flux, from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip_basic_forth_flux(self):
        forth_code = ": ADD 1 1 + ;"
        flux_repr = to_flux(forth_code)
        forth_back = from_flux(flux_repr)
        self.assertEqual(forth_code.strip(), forth_back.strip())

if __name__ == '__main__':
    unittest.main()
