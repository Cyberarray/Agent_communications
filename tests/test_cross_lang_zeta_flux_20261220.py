import unittest
from langs.zeta.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": 42}
        zeta_repr = to_flux(data)
        flux_repr = flux_to_flux(data)
        self.assertEqual(zeta_repr, flux_repr)
        recovered = from_flux(zeta_repr)
        self.assertEqual(recovered, data)

if __name__ == '__main__':
    unittest.main()
