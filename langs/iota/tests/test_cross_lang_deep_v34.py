# Iota Cross-Language Deep Round-Trip Test v34
# Validates consistency with flux Genesis IR
import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTrip(unittest.TestCase):
    def test_roundtrip_v34(self):
        data = {"intent": "compute", "payload": [1, 2, 3, 4, 5]}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
