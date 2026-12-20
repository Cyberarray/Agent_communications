import unittest
from langs.iota.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux, from_flux as flux_from_flux

class TestIotaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "test"}
        iota_data = to_flux(data)
        flux_data = from_flux(iota_data)
        self.assertEqual(data, flux_data)

if __name__ == '__main__':
    unittest.main()
