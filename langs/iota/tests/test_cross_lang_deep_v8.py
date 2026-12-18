# Iota cross-language deep round-trip test v8
import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_v8(self):
        data = {"type": "intent", "payload": "deep_v8_test"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
