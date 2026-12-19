# Iota cross-language deep round-trip test v35
import unittest
from interop import FluxInterop

class TestIotaFluxDeepV35(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "EXEC", "payload": "iota_deep_v35_payload"}
        flux_data = FluxInterop.to_flux(data)
        iota_data = FluxInterop.from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == "__main__":
    unittest.main()
