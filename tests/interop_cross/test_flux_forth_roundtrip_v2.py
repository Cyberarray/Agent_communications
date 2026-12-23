import unittest
from langs.flux.from_flux import from_flux
from langs.forth_minimal.to_flux import to_flux

class TestFluxForthRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        # Example flux code
        flux_code = "(intent: compute, payload: 10)"
        # Convert to forth
        forth_code = from_flux(flux_code)
        # Convert back to flux
        flux_code_back = to_flux(forth_code)
        # Verify
        self.assertEqual(flux_code, flux_code_back)

if __name__ == '__main__':
    unittest.main()
