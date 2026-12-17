# Test for deep round-trip consistency
import unittest
from interop import to_flux, from_flux

class TestRoundTripDeepV23(unittest.TestCase):
    def test_complex_structure(self):
        data = {"type": "call", "func": "add", "args": [1, 2, {"type": "nested", "val": 3}]}
        flux_data = to_flux(data)
        round_tripped = from_flux(flux_data)
        self.assertEqual(data, round_tripped)

if __name__ == "__main__":
    unittest.main()
