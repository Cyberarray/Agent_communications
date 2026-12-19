# Iota cross-language deep round-trip test v32
import unittest
from interop import flux_to_iota, iota_to_flux

class TestIotaFluxInterop(unittest.TestCase):
    def test_roundtrip_v32(self):
        data = {"intent": "compute", "payload": [1, 2, 3]}
        iota_obj = flux_to_iota(data)
        flux_obj = iota_to_flux(iota_obj)
        self.assertEqual(data, flux_obj)

if __name__ == '__main__':
    unittest.main()
