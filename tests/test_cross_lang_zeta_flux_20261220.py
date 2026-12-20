import unittest
from langs.zeta.to_flux import to_flux
from langs.zeta.from_flux import from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(zeta_expr 1 2)"
        flux_repr = to_flux(original)
        back = from_flux(flux_repr)
        self.assertEqual(original, back)

if __name__ == '__main__':
    unittest.main()
