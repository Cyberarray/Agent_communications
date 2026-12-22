import unittest
from langs.forth_minimal.to_flux import translate_to_flux
from langs.forth_minimal.from_flux import translate_from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = "1 2 + ."
        flux_code = translate_to_flux(forth_code)
        back_to_forth = translate_from_flux(flux_code)
        self.assertEqual(forth_code.strip(), back_to_forth.strip())

if __name__ == '__main__':
    unittest.main()
