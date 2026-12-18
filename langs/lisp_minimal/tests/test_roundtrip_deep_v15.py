import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV15(unittest.TestCase):
    def test_complex_nested_structure(self):
        lisp_code = "(define x (lambda (y) (+ y 1)))"
        flux_ir = to_flux(lisp_code)
        lisp_back = from_flux(flux_ir)
        self.assertIn("define", flux_ir)
        self.assertIn("lambda", flux_ir)

if __name__ == '__main__':
    unittest.main()
