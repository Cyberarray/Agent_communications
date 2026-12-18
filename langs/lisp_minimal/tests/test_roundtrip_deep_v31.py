import unittest
from interop import to_flux, from_flux

class TestLispDeepRoundtripV31(unittest.TestCase):
    def test_complex_nested_structure(self):
        # Test a deeply nested Lisp structure
        code = "(define (factorial n) (if (= n 0) 1 (* n (factorial (- n 1)))))"
        flux = to_flux(code)
        roundtrip = from_flux(flux)
        self.assertEqual(code, roundtrip)

if __name__ == '__main__':
    unittest.main()
