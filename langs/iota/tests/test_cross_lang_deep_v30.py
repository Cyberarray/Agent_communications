# Iota cross-language deep round-trip test v30
import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTrip(unittest.TestCase):
    def test_roundtrip_v30(self):
        data = {"intent": "compute", "payload": [1, 2, 3, 4, 5], "meta": "v30"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
