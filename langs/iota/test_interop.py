import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestInterop(unittest.TestCase):
    def test_round_trip(self):
        original = "1 + 2"
        flux_code = to_flux(original)
        recovered = from_flux(flux_code)
        self.assertEqual(original, recovered)

if __name__ == "__main__":
    unittest.main()
