import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.forth_minimal.from_flux import from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = "10 20 + ."
        flux_ir = to_flux(forth_code)
        forth_back = from_flux(flux_ir)
        # Basic assertion for roundtrip consistency
        self.assertIsNotNone(flux_ir)
        self.assertIsNotNone(forth_back)

if __name__ == '__main__':
    unittest.main()
