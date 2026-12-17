import unittest
from interop import to_flux, from_flux

class TestLispDeepRoundTrip(unittest.TestCase):
    def test_complex_nested_structure(self):
        code = "(define x (lambda (a b) (+ a b)))"
        flux_rep = to_flux(code)
        lisp_rep = from_flux(flux_rep)
        self.assertEqual(code, lisp_rep)

if __name__ == '__main__':
    unittest.main()
