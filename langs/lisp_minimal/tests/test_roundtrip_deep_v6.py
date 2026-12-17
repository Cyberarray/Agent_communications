import unittest
from interop import to_flux, from_flux

class TestLispInteropDeepV6(unittest.TestCase):
    def test_complex_nested_roundtrip(self):
        # Test a complex nested structure
        original = "(define x (lambda (y) (+ y 1)))"
        flux_repr = to_flux(original)
        roundtrip = from_flux(flux_repr)
        self.assertEqual(original, roundtrip)

if __name__ == '__main__':
    unittest.main()
