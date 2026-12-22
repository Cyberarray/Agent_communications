import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.flux.from_flux import from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = "10 20 + ."
        flux_ir = to_flux(forth_code)
        forth_back = from_flux(flux_ir)
        # Simple assertion for now
        self.assertIn("10", flux_ir)
        self.assertIn("20", flux_ir)

if __name__ == "__main__":
    unittest.main()
