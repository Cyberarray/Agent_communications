# Test for zeta interop robustness
import unittest
from langs.zeta.interop import to_flux, from_flux

class TestZetaInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "test", "payload": "zeta_data"}
        flux_data = to_flux(data)
        zeta_data = from_flux(flux_data)
        self.assertEqual(data, zeta_data)

if __name__ == '__main__':
    unittest.main()
