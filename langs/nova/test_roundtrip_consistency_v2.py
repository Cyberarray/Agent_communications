import unittest
from interop import to_flux, from_flux

class TestNovaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_consistency(self):
        code = "(define x 10)"
        flux_repr = to_flux(code)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(code, nova_repr)

if __name__ == '__main__':
    unittest.main()
