# Cross-language round-trip test: iota <-> zeta
import unittest
from langs.iota.interop import to_flux as iota_to_flux, from_flux as flux_to_iota
from langs.zeta.interop import to_flux as zeta_to_flux, from_flux as flux_to_zeta

class TestIotaZetaInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(iota_data 123)"
        flux = iota_to_flux(original)
        zeta_data = flux_to_zeta(flux)
        flux_back = zeta_to_flux(zeta_data)
        final = flux_to_iota(flux_back)
        self.assertEqual(original, final)

if __name__ == '__main__':
    unittest.main()
