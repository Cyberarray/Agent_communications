import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV9(unittest.TestCase):
    def test_complex_nested_structure(self):
        lisp_code = "(define x (list 1 2 (list 3 4)))"
        flux_ir = to_flux(lisp_code)
        roundtrip_lisp = from_flux(flux_ir)
        # Basic structural check
        self.assertIn("define", roundtrip_lisp)
        self.assertIn("list", roundtrip_lisp)

if __name__ == '__main__':
    unittest.main()
