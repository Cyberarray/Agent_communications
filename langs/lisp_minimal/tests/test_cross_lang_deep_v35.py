import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTripV35(unittest.TestCase):
    def test_complex_nested_structure(self):
        # Test deep nesting interoperability
        data = {"type": "call", "args": [1, {"type": "list", "val": [2, 3]}, 4]}
        flux_data = to_flux(data)
        round_trip = from_flux(flux_data)
        self.assertEqual(data, round_trip)

if __name__ == '__main__':
    unittest.main()
