import unittest
from interop import to_flux, from_flux

class TestIotaFluxInteropV25(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "call", "target": "iota_node", "payload": [1, 2, 3, {"nested": "value"}]}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
