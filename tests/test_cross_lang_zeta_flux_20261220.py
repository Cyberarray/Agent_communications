import unittest
from langs.zeta.interop import to_flux, from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "test_payload"}
        flux_data = to_flux(data)
        zeta_data = from_flux(flux_data)
        self.assertEqual(data, zeta_data)

if __name__ == '__main__':
    unittest.main()
