import unittest
from langs.flux.interop import to_flux as flux_to_zeta
from langs.zeta.interop import from_flux as zeta_to_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "test_data"}
        zeta_repr = flux_to_zeta(data)
        flux_repr = zeta_to_flux(zeta_repr)
        self.assertEqual(data, flux_repr)

if __name__ == '__main__':
    unittest.main()
