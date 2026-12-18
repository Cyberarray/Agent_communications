import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV24(unittest.TestCase):
    def test_complex_nested_structure(self):
        # Test a deeply nested Lisp expression
        lisp_expr = "(define (add x y) (+ x y))"
        flux_repr = to_flux(lisp_expr)
        roundtrip = from_flux(flux_repr)
        self.assertEqual(lisp_expr, roundtrip)

if __name__ == '__main__':
    unittest.main()
