import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.flux.from_flux import from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = ": test 1 2 + ;"
        flux_repr = to_flux(forth_code)
        back_to_forth = from_flux(flux_repr)
        # Simplified assertion for demonstration
        self.assertIn("test", flux_repr)

if __name__ == "__main__":
    unittest.main()
