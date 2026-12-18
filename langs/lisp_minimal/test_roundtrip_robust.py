import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripRobust(unittest.TestCase):
    def test_complex_nested_expression(self):
        code = "(add (mul 2 3) (sub 10 4))"
        flux_rep = to_flux(code)
        back_to_lisp = from_flux(flux_rep)
        self.assertEqual(code, back_to_lisp)

    def test_empty_expression(self):
        code = "()"
        flux_rep = to_flux(code)
        back_to_lisp = from_flux(flux_rep)
        self.assertEqual(code, back_to_lisp)

if __name__ == '__main__':
    unittest.main()
