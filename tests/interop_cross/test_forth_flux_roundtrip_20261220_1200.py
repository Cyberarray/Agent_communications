import unittest
import sys
import os
sys.path.append(os.getcwd())
from langs.forth_minimal.to_flux import translate_to_flux
from langs.forth_minimal.from_flux import translate_from_flux

class TestForthFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = "10 20 + ."
        flux_code = translate_to_flux(forth_code)
        back_to_forth = translate_from_flux(flux_code)
        self.assertEqual(forth_code.strip(), back_to_forth.strip())

if __name__ == "__main__":
    unittest.main()
