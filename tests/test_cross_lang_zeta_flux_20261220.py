import unittest
from langs.flux.interop import to_flux, from_flux
from langs.zeta.interop import to_flux as zeta_to_flux, from_flux as zeta_from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "test", "payload": "zeta_to_flux_roundtrip"}
        flux_repr = zeta_to_flux(data)
        zeta_repr = zeta_from_flux(flux_repr)
        self.assertEqual(data, zeta_repr)

if __name__ == '__main__':
    unittest.main()
