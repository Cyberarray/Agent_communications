import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestLispInteropRobust(unittest.TestCase):
    def test_roundtrip_consistency(self):
        original = "(define x 10)"
        flux_repr = to_flux(original)
        back = from_flux(flux_repr)
        self.assertEqual(original, back)

if __name__ == '__main__':
    unittest.main()
