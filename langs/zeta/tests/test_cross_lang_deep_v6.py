# Zeta cross-language deep round-trip test v6
import unittest
from interop import to_flux, from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip_v6(self):
        data = {"type": "intent", "payload": "zeta_to_flux_v6_test"}
        flux_data = to_flux(data)
        zeta_data = from_flux(flux_data)
        self.assertEqual(data, zeta_data)

if __name__ == '__main__':
    unittest.main()
