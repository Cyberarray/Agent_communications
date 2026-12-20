import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.flux.from_flux import from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = ": test 1 2 + ;"
        flux_ir = to_flux(forth_code)
        forth_back = from_flux(flux_ir)
        # Basic assertion for roundtrip consistency
        self.assertIn("test", forth_back)
        self.assertIn("1", forth_back)
        self.assertIn("2", forth_back)
        self.assertIn("+", forth_back)

if __name__ == "__main__":
    unittest.main()
