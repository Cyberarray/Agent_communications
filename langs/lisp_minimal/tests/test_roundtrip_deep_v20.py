import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV20(unittest.TestCase):
    def test_roundtrip_complex_expression(self):
        expr = "(define x 10)"
        flux_rep = to_flux(expr)
        lisp_rep = from_flux(flux_rep)
        self.assertEqual(expr, lisp_rep)

if __name__ == '__main__':
    unittest.main()
