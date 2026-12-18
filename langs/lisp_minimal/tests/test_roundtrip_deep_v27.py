import unittest
from interop import to_flux, from_flux

class TestLispRoundtripDeepV27(unittest.TestCase):
    def test_complex_nested_structure(self):
        # Test a complex nested Lisp structure
        original = "(define (add x y) (+ x y))"
        flux_repr = to_flux(original)
        roundtrip = from_flux(flux_repr)
        self.assertEqual(original, roundtrip)

if __name__ == '__main__':
    unittest.main()
