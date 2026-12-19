# Cross-language deep round-trip test v42
# Target: iota <-> flux
import unittest
from langs.iota.interop import to_flux, from_flux

class TestIotaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_v42(self):
        data = {"intent": "EXEC", "payload": "iota_v42_payload"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
