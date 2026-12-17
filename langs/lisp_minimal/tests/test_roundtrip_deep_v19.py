import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV19(unittest.TestCase):
    def test_complex_nested_structure(self):
        lisp_code = "(define x (lambda (a b) (+ a b)))"
        flux_rep = to_flux(lisp_code)
        lisp_rep = from_flux(flux_rep)
        self.assertEqual(lisp_code, lisp_rep)

if __name__ == '__main__':
    unittest.main()
