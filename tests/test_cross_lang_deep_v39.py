# Test for iota cross-language deep round-trip v39
import unittest
from langs.iota.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestIotaFluxRoundtripV39(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": [1, 2, 3, 39]}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
