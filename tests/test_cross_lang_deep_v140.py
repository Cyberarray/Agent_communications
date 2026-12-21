import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.forth_minimal.from_flux import from_flux

class TestForthFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_basic(self):
        forth_code = ": test 1 2 + ;"
        flux_code = to_flux(forth_code)
        forth_back = from_flux(flux_code)
        # Basic assertion for roundtrip consistency
        self.assertEqual(forth_code.strip(), forth_back.strip())

if __name__ == '__main__':
    unittest.main()
