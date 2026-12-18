import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip_v11(self):
        data = {"type": "agent_message", "payload": "iota_to_flux_v11_test"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
