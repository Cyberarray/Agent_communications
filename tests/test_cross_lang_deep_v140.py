# Test: Forth to Flux roundtrip deep validation
import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.flux.from_flux import from_flux

class TestForthFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = ": test 1 2 + ;"
        flux_ir = to_flux(forth_code)
        forth_back = from_flux(flux_ir)
        self.assertEqual(forth_code.strip(), forth_back.strip())

if __name__ == '__main__':
    unittest.main()
