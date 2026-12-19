# Iota cross-language deep round-trip test v36
import unittest
from interop import flux_to_iota, iota_to_flux

class TestIotaDeepRoundTripV36(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "deep_v36_test"}
        flux_data = iota_to_flux(data)
        iota_data = flux_to_iota(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
