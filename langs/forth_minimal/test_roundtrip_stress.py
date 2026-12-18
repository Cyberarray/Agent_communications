import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestForthFluxRoundtripStress(unittest.TestCase):
    def test_complex_roundtrip(self):
        code = "10 20 + 30 *"
        flux = to_flux(code)
        forth = from_flux(flux)
        self.assertEqual(code, forth)

if __name__ == '__main__':
    unittest.main()
