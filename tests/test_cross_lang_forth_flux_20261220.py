import unittest
from langs.forth_minimal.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = "1 2 + ."
        flux_repr = to_flux(forth_code)
        back_to_forth = from_flux(flux_repr)
        self.assertEqual(forth_code, back_to_forth)

if __name__ == '__main__':
    unittest.main()
