import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV18(unittest.TestCase):
    def test_complex_nested_expression(self):
        lisp_code = "(define x (lambda (a b) (+ a b)))"
        flux_ir = to_flux(lisp_code)
        roundtrip_lisp = from_flux(flux_ir)
        self.assertEqual(lisp_code, roundtrip_lisp)

if __name__ == '__main__':
    unittest.main()
