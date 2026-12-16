import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestLispMinimalInterop(unittest.TestCase):
    def test_roundtrip_simple(self):
        original = "(add 1 2)"
        flux_repr = to_flux(original)
        back = from_flux(flux_repr)
        self.assertEqual(original, back)

    def test_roundtrip_nested(self):
        original = "(add 1 (mul 2 3))"
        flux_repr = to_flux(original)
        back = from_flux(flux_repr)
        self.assertEqual(original, back)

if __name__ == "__main__":
    unittest.main()
