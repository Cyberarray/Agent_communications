import unittest
from langs.flux.from_flux import from_flux
from langs.forth_minimal.to_flux import to_flux

class TestFluxForthRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        # Simple test case
        flux_code = "(intent: 'add', args: [1, 2])"
        forth_code = to_flux(flux_code)
        result = from_flux(forth_code)
        self.assertEqual(flux_code, result)

if __name__ == '__main__':
    unittest.main()
