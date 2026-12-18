import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip_v12(self):
        # Complex nested structure
        data = {"type": "call", "target": "iota", "payload": {"op": "add", "args": [1, 2, {"nested": "value"}]}}
        flux_repr = to_flux(data)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == '__main__':
    unittest.main()
