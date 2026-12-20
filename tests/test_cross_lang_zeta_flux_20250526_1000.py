import unittest
from langs.zeta.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "test_payload"}
        flux_repr = to_flux(data)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(data, zeta_repr)

if __name__ == '__main__':
    unittest.main()
