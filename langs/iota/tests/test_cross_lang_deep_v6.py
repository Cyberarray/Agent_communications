import unittest
from interop import to_flux, from_flux

class TestIotaFluxInterop(unittest.TestCase):
    def test_roundtrip_v6(self):
        data = {"type": "iota_op", "payload": "deep_v6_test_payload"}
        flux_repr = to_flux(data)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == '__main__':
    unittest.main()
