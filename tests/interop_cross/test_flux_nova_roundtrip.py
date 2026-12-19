import unittest
from langs.flux.to_flux import to_flux
from langs.nova.from_flux import from_flux

class TestFluxNovaRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        original = "(define x 10)"
        flux_repr = to_flux(original)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(original, nova_repr)

if __name__ == '__main__':
    unittest.main()
