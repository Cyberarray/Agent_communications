import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip_v20(self):
        # Test complex nested structure
        original = {"type": "call", "target": "iota_proc", "args": [1, 2, {"nested": "data"}]}
        flux_repr = to_flux(original)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(original, iota_repr)

if __name__ == '__main__':
    unittest.main()
