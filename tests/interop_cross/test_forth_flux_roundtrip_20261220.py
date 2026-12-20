import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.forth_minimal.from_flux import from_flux

class TestForthFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = ": test 1 2 + ;"
        flux_code = to_flux(forth_code)
        back_to_forth = from_flux(flux_code)
        self.assertEqual(forth_code.strip(), back_to_forth.strip())

if __name__ == '__main__':
    unittest.main()
