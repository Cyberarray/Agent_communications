import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV14(unittest.TestCase):
    def test_complex_nested_structure(self):
        # Test a deeply nested Lisp structure
        lisp_code = "(define x (lambda (a b) (+ a (* b 2))))"
        flux_rep = to_flux(lisp_code)
        lisp_rep = from_flux(flux_rep)
        self.assertEqual(lisp_code, lisp_rep)

if __name__ == '__main__':
    unittest.main()
