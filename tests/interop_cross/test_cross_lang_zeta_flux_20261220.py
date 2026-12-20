# Test for Zeta to Flux interop
import unittest
from langs.zeta.interop import to_flux, from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(zeta_expr)"
        flux_repr = to_flux(original)
        back = from_flux(flux_repr)
        self.assertEqual(original, back)

if __name__ == '__main__':
    unittest.main()
