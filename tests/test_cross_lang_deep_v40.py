# Iota cross-language deep round-trip test v40
import unittest
from iota.interop import to_flux, from_flux

class TestIotaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_v40(self):
        data = {"type": "iota_payload", "value": 40, "meta": "deep_v40"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == "__main__":
    unittest.main()
