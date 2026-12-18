import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTripV46(unittest.TestCase):
    def test_roundtrip_complex_expression(self):
        # Test complex nested expression
        lisp_expr = "(define x (+ 1 (* 2 3)))"
        flux_repr = to_flux(lisp_expr)
        back_to_lisp = from_flux(flux_repr)
        self.assertEqual(lisp_expr, back_to_lisp)

if __name__ == '__main__':
    unittest.main()
