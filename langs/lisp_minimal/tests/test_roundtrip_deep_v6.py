import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV6(unittest.TestCase):
    def test_complex_nested_structure(self):
        # Test deep nesting
        lisp_code = "(define x (lambda (a b) (if (> a b) a b)))"
        flux_ir = to_flux(lisp_code)
        roundtrip = from_flux(flux_ir)
        self.assertEqual(lisp_code, roundtrip)

if __name__ == '__main__':
    unittest.main()
