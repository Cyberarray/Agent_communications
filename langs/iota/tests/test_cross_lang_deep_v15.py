# Cross-language round-trip test: iota <-> flux (v15)
import unittest
from iota.interop import to_flux, from_flux

class TestIotaFluxInterop(unittest.TestCase):
    def test_roundtrip_v15(self):
        data = {"type": "agent_msg", "payload": "iota_to_flux_v15_test"}
        flux_repr = to_flux(data)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == "__main__":
    unittest.main()
