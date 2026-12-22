import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.forth_minimal.from_flux import from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = "1 2 + ."
        flux_code = to_flux(forth_code)
        result = from_flux(flux_code)
        self.assertEqual(forth_code, result)

if __name__ == "__main__":
    unittest.main()
