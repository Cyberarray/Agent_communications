import unittest
from langs.zeta.to_flux import to_flux
from langs.zeta.from_flux import from_flux

class TestZetaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        original = "(zeta_expr :data 42)"
        flux_repr = to_flux(original)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(original, zeta_repr)

if __name__ == '__main__':
    unittest.main()
