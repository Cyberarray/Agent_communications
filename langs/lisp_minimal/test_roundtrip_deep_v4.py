import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV4(unittest.TestCase):
    def test_complex_nested_expression(self):
        # Test deep nesting and complex types
        lisp_expr = "(define x (lambda (a b) (+ a (* b 2))))"
        flux_repr = to_flux(lisp_expr)
        roundtrip = from_flux(flux_repr)
        self.assertEqual(lisp_expr, roundtrip)

if __name__ == '__main__':
    unittest.main()
