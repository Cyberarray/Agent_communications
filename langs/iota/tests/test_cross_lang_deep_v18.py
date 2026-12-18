import unittest
from iota.interop import to_flux, from_flux

class TestIotaFluxRoundTripV18(unittest.TestCase):
    def test_complex_structure(self):
        # Test deep nested structure round-trip
        data = {"type": "intent", "payload": {"id": "iota_v18", "val": [1, 2, {"a": 3}]}}
        flux_repr = to_flux(data)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == "__main__":
    unittest.main()
