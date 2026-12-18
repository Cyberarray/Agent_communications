import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip(self):
        # Test complex nested structure
        original = {"type": "call", "target": "agent_a", "args": [1, 2, {"nested": "data"}]}
        flux_rep = to_flux(original)
        iota_rep = from_flux(flux_rep)
        self.assertEqual(original, iota_rep)

if __name__ == '__main__':
    unittest.main()
