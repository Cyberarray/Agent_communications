import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTripV22(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "iota_payload", "value": 22, "meta": "deep_v22"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
