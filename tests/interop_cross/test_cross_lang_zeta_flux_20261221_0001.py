# Test cross-language round-trip between zeta and flux
import unittest
from langs.zeta.interop import to_flux, from_flux
from langs.flux.interop import to_zeta, from_zeta

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(zeta_payload :data 42)"
        flux_repr = to_flux(original)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(original, zeta_repr)

if __name__ == '__main__':
    unittest.main()
