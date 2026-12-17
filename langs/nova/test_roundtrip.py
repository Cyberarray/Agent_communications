import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestNovaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_identity(self):
        original = "(define x 10)"
        flux_repr = to_flux(original)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(original, nova_repr)

if __name__ == '__main__':
    unittest.main()
