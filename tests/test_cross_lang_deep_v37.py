import unittest
from langs.iota.interop import from_flux, to_flux
from langs.flux.interop import from_flux as flux_from_flux, to_flux as flux_to_flux

class TestIotaFluxRoundtripV37(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "deep_v37_test_payload"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(iota_data["payload"], "deep_v37_test_payload")

if __name__ == '__main__':
    unittest.main()
