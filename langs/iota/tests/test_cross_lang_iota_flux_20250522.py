import unittest
from iota.interop import to_flux, from_flux

class TestIotaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "test_payload"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
