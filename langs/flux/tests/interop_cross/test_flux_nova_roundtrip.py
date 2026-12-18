import unittest
from flux.interop import to_flux, from_flux
from nova.interop import to_flux as nova_to_flux, from_flux as nova_from_flux

class TestFluxNovaRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        original = "(define x 10)"
        flux_repr = nova_to_flux(original)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(original, nova_repr)

if __name__ == '__main__':
    unittest.main()
