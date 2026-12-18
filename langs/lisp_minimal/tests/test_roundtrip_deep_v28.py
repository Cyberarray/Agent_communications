import unittest
from interop import to_flux, from_flux

class TestLispInteropDeepV28(unittest.TestCase):
    def test_roundtrip_complex_expression(self):
        original = "(define x 10)"
        flux_repr = to_flux(original)
        back = from_flux(flux_repr)
        self.assertEqual(original, back)

if __name__ == '__main__':
    unittest.main()
