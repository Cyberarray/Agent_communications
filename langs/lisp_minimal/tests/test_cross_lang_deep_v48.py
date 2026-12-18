import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxRoundTripV48(unittest.TestCase):
    def test_roundtrip_complex_expression(self):
        # Complex nested expression
        expr = "(define (add x y) (+ x y))"
        flux_repr = lisp_to_flux(expr)
        lisp_repr = flux_to_lisp(flux_repr)
        self.assertEqual(expr, lisp_repr)

if __name__ == '__main__':
    unittest.main()
