# Test for deep round-trip consistency between lisp_minimal and flux
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripV21(unittest.TestCase):
    def test_complex_nested_expression(self):
        expr = "(define (add x y) (+ x y))"
        flux_rep = to_flux(expr)
        lisp_rep = from_flux(flux_rep)
        self.assertEqual(expr, lisp_rep)

if __name__ == '__main__':
    unittest.main()
