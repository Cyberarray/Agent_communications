import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTripV21(unittest.TestCase):
    def test_deep_roundtrip(self):
        data = {"type": "complex", "payload": [1, 2, {"nested": "value"}], "meta": "v21"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == "__main__":
    unittest.main()
