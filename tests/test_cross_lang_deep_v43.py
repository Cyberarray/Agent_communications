import unittest
from langs.iota.interop import from_flux, to_flux
from langs.flux.interop import from_flux as flux_from_flux, to_flux as flux_to_flux

class TestIotaFluxRoundTripV43(unittest.TestCase):
    def test_roundtrip_v43(self):
        data = {"type": "intent", "payload": "deep_v43_test_payload"}
        flux_repr = to_flux(data)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(iota_repr["payload"], "deep_v43_test_payload")

if __name__ == "__main__":
    unittest.main()
