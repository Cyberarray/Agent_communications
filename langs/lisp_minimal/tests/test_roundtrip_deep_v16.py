import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV16(unittest.TestCase):
    def test_complex_nested_structure(self):
        lisp_code = "(define x (lambda (a b) (+ a (* b 2))))"
        flux_ir = to_flux(lisp_code)
        roundtrip_lisp = from_flux(flux_ir)
        self.assertEqual(lisp_code, roundtrip_lisp)

if __name__ == '__main__':
    unittest.main()
