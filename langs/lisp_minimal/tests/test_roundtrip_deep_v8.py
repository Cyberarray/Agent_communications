import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV8(unittest.TestCase):
    def test_complex_nested_expression(self):
        code = "(define x (lambda (a b) (+ a b)))"
        flux = to_flux(code)
        roundtrip = from_flux(flux)
        self.assertEqual(code, roundtrip)

if __name__ == "__main__":
    unittest.main()
