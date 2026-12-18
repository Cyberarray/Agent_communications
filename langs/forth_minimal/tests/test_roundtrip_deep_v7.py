import unittest
from interop import to_flux, from_flux

class TestForthRoundtripDeepV7(unittest.TestCase):
    def test_complex_structure(self):
        code = ": test 1 2 + ;"
        flux = to_flux(code)
        forth = from_flux(flux)
        self.assertEqual(code, forth)

if __name__ == '__main__':
    unittest.main()
