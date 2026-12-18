# Cross-language deep round-trip test v29
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_deep_structure(self):
        data = {"type": "expression", "value": ["add", 1, ["mul", 2, 3]]}
        flux_repr = to_flux(data)
        round_trip = from_flux(flux_repr)
        self.assertEqual(data, round_trip)

if __name__ == "__main__":
    unittest.main()
