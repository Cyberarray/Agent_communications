import unittest
from langs.flux.interop import to_flux, from_flux
from langs.zeta.interop import to_flux as zeta_to_flux, from_flux as zeta_from_flux

class TestZetaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "test_payload"}
        flux_repr = zeta_to_flux(data)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(data, zeta_repr)

if __name__ == '__main__':
    unittest.main()
