import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip_v29(self):
        # Test complex nested structure
        data = {"type": "call", "func": "map", "args": [1, 2, 3]}
        flux_data = to_flux(data)
        roundtrip = from_flux(flux_data)
        self.assertEqual(data, roundtrip)

if __name__ == '__main__':
    unittest.main()
