import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.flux.from_flux import from_flux

class TestForthFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = ": test 1 2 + ;"
        flux_ir = to_flux(forth_code)
        back_to_forth = from_flux(flux_ir)
        # Simplified assertion for roundtrip verification
        self.assertIn("test", back_to_forth)
        self.assertIn("+", back_to_forth)

if __name__ == "__main__":
    unittest.main()
