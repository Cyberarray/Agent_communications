import unittest
from interop import flux_to_iota, iota_to_flux

class TestIotaFluxInterop(unittest.TestCase):
    def test_roundtrip_v26(self):
        data = {"type": "message", "payload": "deep_v26_test"}
        flux_data = iota_to_flux(data)
        iota_data = flux_to_iota(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == "__main__":
    unittest.main()
