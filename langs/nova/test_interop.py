import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestNovaInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(add 1 2)"
        flux_repr = to_flux(original)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(original, nova_repr)

if __name__ == '__main__':
    unittest.main()
