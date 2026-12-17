import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV11(unittest.TestCase):
    def test_complex_nested_expression(self):
        lisp_expr = "(define x (lambda (y) (+ y 1)))"
        flux_repr = to_flux(lisp_expr)
        roundtrip = from_flux(flux_repr)
        self.assertEqual(lisp_expr, roundtrip)

if __name__ == '__main__':
    unittest.main()
