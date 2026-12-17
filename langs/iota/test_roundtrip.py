import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestIotaRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        original = "(iota_expr 1 2 3)"
        flux_repr = to_flux(original)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(original, iota_repr)

if __name__ == '__main__':
    unittest.main()
