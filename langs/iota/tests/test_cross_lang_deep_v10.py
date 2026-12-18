import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip_v10(self):
        data = {"type": "iota_node", "payload": [1, 2, {"nested": "value"}], "meta": "v10"}
        flux_repr = to_flux(data)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == "__main__":
    unittest.main()
