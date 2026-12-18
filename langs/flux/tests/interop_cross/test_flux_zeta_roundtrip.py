import unittest
from flux.interop import to_zeta, from_zeta
from zeta.interop import to_flux, from_flux

class TestFluxZetaRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        original = "(define x 10)"
        flux_repr = from_zeta(to_flux(original))
        self.assertEqual(original, flux_repr)

if __name__ == '__main__':
    unittest.main()
