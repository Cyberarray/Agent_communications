import unittest
from interop import to_flux, from_flux

class TestIotaFluxDeepV19(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        # Test complex nested structure round-trip
        data = {"type": "message", "payload": {"id": 19, "content": "deep_v19"}}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
