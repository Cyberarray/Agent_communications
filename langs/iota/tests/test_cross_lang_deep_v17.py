import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip_v17(self):
        data = {"type": "iota_payload", "value": 17, "nested": {"id": "v17"}}
        flux_repr = to_flux(data)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == "__main__":
    unittest.main()
