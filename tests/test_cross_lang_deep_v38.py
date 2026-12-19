# Iota cross-language deep round-trip test v38
import unittest
from langs.iota.interop import to_flux, from_flux

class TestIotaDeepRoundTripV38(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "deep_v38_test"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
