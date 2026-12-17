import unittest
from interop import to_flux, from_flux

class TestLispFluxDeepRoundtrip(unittest.TestCase):
    def test_complex_nested_structure(self):
        lisp_code = "(define x (lambda (a b) (+ a b)))"
        flux_ir = to_flux(lisp_code)
        lisp_back = from_flux(flux_ir)
        # Verify roundtrip integrity
        self.assertEqual(lisp_code, lisp_back)

if __name__ == '__main__':
    unittest.main()
