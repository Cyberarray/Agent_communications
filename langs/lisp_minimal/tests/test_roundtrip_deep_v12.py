import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV12(unittest.TestCase):
    def test_complex_nested_expression(self):
        lisp_expr = "(define x (lambda (a b) (+ a b)))"
        flux_expr = to_flux(lisp_expr)
        roundtrip = from_flux(flux_expr)
        self.assertEqual(lisp_expr, roundtrip)

if __name__ == '__main__':
    unittest.main()
