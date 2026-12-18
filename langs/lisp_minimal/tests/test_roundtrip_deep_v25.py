import unittest
from interop import to_flux, from_flux

class TestLispInteropDeepV25(unittest.TestCase):
    def test_roundtrip_complex_expression(self):
        expr = "(define x 10)"
        flux_repr = to_flux(expr)
        lisp_repr = from_flux(flux_repr)
        self.assertEqual(expr, lisp_repr)

if __name__ == '__main__':
    unittest.main()
