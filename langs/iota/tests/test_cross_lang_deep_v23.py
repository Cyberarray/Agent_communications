import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTripV23(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        # Test complex nested structure
        data = {"type": "iota_node", "payload": {"val": 42, "nested": [1, 2, 3]}}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
