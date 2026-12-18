import unittest
from langs.lisp_minimal.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestLispFluxRoundTripV33(unittest.TestCase):
    def test_roundtrip_complex_expression(self):
        # Test a more complex nested structure
        original = "(define x (lambda (y) (+ y 1)))"
        flux_repr = to_flux(original)
        back_to_lisp = from_flux(flux_repr)
        self.assertEqual(original, back_to_lisp)

if __name__ == '__main__':
    unittest.main()
