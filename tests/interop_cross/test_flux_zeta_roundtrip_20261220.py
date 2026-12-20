import unittest
from langs.flux.interop import to_flux, from_flux
from langs.zeta.interop import to_flux as zeta_to_flux, from_flux as zeta_from_flux

class TestZetaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": 42}
        # Zeta -> Flux -> Zeta
        flux_data = zeta_to_flux(data)
        zeta_data = zeta_from_flux(flux_data)
        self.assertEqual(data, zeta_data)

if __name__ == '__main__':
    unittest.main()
