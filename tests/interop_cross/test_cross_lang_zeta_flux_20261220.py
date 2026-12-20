import unittest
from langs.zeta.interop import to_flux, from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = {"intent": "test", "payload": "zeta_to_flux_data"}
        flux_data = to_flux(original)
        zeta_data = from_flux(flux_data)
        self.assertEqual(original, zeta_data)

if __name__ == "__main__":
    unittest.main()
