import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestNovaInterop(unittest.TestCase):
    def test_roundtrip_simple(self):
        original = "(add 1 2)"
        flux_repr = to_flux(original)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(original, nova_repr)

    def test_roundtrip_nested(self):
        original = "(add 1 (mul 2 3))"
        flux_repr = to_flux(original)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(original, nova_repr)

if __name__ == '__main__':
    unittest.main()
