import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestInterop(unittest.TestCase):
    def test_roundtrip(self):
        forth_code = "1 2 +"
        flux_msg = to_flux(forth_code)
        recovered_code = from_flux(flux_msg)
        self.assertEqual(forth_code, recovered_code)

    def test_complex_roundtrip(self):
        forth_code = ": square dup * ; 5 square"
        flux_msg = to_flux(forth_code)
        recovered_code = from_flux(flux_msg)
        self.assertEqual(forth_code, recovered_code)

if __name__ == "__main__":
    unittest.main()
