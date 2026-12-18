import unittest
from interop import to_flux, from_flux

class TestForthInteropDeepV4(unittest.TestCase):
    def test_complex_roundtrip(self):
        forth_code = ": square dup * ; 5 square"
        flux_rep = to_flux(forth_code)
        roundtrip = from_flux(flux_rep)
        self.assertEqual(forth_code, roundtrip)

if __name__ == '__main__':
    unittest.main()
