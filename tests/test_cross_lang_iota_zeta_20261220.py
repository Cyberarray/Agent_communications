import unittest
from langs.iota.interop import to_flux as iota_to_flux, from_flux as flux_to_iota
from langs.zeta.interop import to_flux as zeta_to_flux, from_flux as flux_to_zeta

class TestIotaZetaInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(iota_expr)"
        flux = iota_to_flux(original)
        zeta_expr = flux_to_zeta(flux)
        flux_back = zeta_to_flux(zeta_expr)
        self.assertEqual(flux, flux_back)

if __name__ == '__main__':
    unittest.main()
