# Iota cross-language deep round-trip test v31
import unittest
from interop import flux_to_iota, iota_to_flux

class TestIotaFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip_v31(self):
        data = {"intent": "compute", "payload": {"op": "add", "args": [10, 20]}, "meta": {"version": "v31"}}
        flux_data = iota_to_flux(data)
        iota_data = flux_to_iota(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
