import unittest
from langs.iota.interop import to_flux as iota_to_flux
from langs.zeta.interop import from_flux as flux_to_zeta

class TestIotaZetaInterop(unittest.TestCase):
    def test_roundtrip(self):
        # Simple test case
        iota_code = "(iota_op 1 2)"
        flux_code = iota_to_flux(iota_code)
        zeta_code = flux_to_zeta(flux_code)
        self.assertIn("zeta", zeta_code)

if __name__ == '__main__':
    unittest.main()
