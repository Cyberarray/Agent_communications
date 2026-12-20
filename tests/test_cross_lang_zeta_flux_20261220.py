import unittest
from langs.zeta.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "test_data"}
        zeta_data = to_flux(data)
        flux_data = from_flux(zeta_data)
        self.assertEqual(data, flux_data)

if __name__ == '__main__':
    unittest.main()
