import unittest
from iota.interop import to_flux, from_flux

class TestIotaFluxInteropV24(unittest.TestCase):
    def test_roundtrip_v24(self):
        data = {"type": "test", "payload": "iota_v24_deep_test"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
