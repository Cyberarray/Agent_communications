import unittest
from langs.flux.interop import to_flux, from_flux
from langs.zeta.interop import to_flux as zeta_to_flux, from_flux as zeta_from_flux

class TestFluxZetaRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "test", "payload": "hello_zeta"}
        flux_data = to_flux(data)
        zeta_data = zeta_from_flux(flux_data)
        back_to_flux = zeta_to_flux(zeta_data)
        self.assertEqual(flux_data, back_to_flux)

if __name__ == "__main__":
    unittest.main()
