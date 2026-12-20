import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.forth_minimal.from_flux import from_flux

class TestForthFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        code = "1 2 + ."
        flux_ir = to_flux(code)
        forth_code = from_flux(flux_ir)
        self.assertEqual(code.strip(), forth_code.strip())

if __name__ == '__main__':
    unittest.main()
