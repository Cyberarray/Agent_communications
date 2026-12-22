import unittest
from langs.forth_minimal.to_flux import to_flux
from langs.flux.from_flux import from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip_complex(self):
        forth_code = "10 20 * 5 / ."
        flux_ir = to_flux(forth_code)
        forth_back = from_flux(flux_ir)
        self.assertEqual(forth_code.strip(), forth_back.strip())

if __name__ == '__main__':
    unittest.main()
